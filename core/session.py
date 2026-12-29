from __future__ import annotations

import json
import re
import subprocess
from dataclasses import dataclass

import psutil
from Xlib import display


class SessionError(RuntimeError):
    """Raised when a valid game session cannot be established."""


@dataclass(frozen=True)
class GameSession:
    """Connection information for a running headless game session."""

    pid: int
    display: str
    pipewire_node: int

    @classmethod
    def discover(cls) -> GameSession:
        """Discover and validate a running Gamescope session."""

        process = cls._find_gamescope()

        session = cls(
            pid=process.pid,
            display=cls._find_display(),
            pipewire_node=cls._find_pipewire_node(),
        )

        session.validate()

        return session

    @staticmethod
    def _is_headless_gamescope(process: psutil.Process) -> bool:
        """Check whether a process is a headless Gamescope instance."""

        try:
            if process.name().lower() not in {
                "gamescope",
                "gamescope-wl",
            }:
                return False

            args = process.cmdline()

            # Inspect Gamescope arguments, not the launched game's arguments.
            if "--" in args:
                args = args[: args.index("--")]

            return "--backend=headless" in args or any(
                args[i : i + 2] == ["--backend", "headless"] for i in range(len(args))
            )

        except (psutil.NoSuchProcess, psutil.AccessDenied):
            return False

    @classmethod
    def _find_gamescope(cls) -> psutil.Process:
        """Find a unique headless Gamescope process."""

        processes = [
            process
            for process in psutil.process_iter()
            if cls._is_headless_gamescope(process)
        ]

        if not processes:
            raise SessionError("No headless Gamescope session found.")

        if len(processes) > 1:
            raise SessionError("Multiple headless Gamescope sessions found.")

        return processes[0]

    @staticmethod
    def _find_display() -> str:
        """Find the XWayland display used by Gamescope."""

        displays = set()

        for process in psutil.process_iter(["name", "cmdline"]):
            try:
                name = (process.info["name"] or "").lower()

                if name != "xwayland":
                    continue

                args = process.info["cmdline"] or []

                # Identify Gamescope's XWayland instance.
                if "-force-xrandr-emulation" not in args:
                    continue

                if "-noTouchPointerEmulation" not in args:
                    continue

                for arg in args:
                    if re.fullmatch(r":\d+", arg):
                        displays.add(arg)

            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue

        if not displays:
            raise SessionError("Gamescope XWayland display not found.")

        if len(displays) > 1:
            raise SessionError("Multiple Gamescope XWayland displays found.")

        return displays.pop()

    @staticmethod
    def _find_pipewire_node() -> int:
        """Find a unique Gamescope PipeWire video source."""

        try:
            result = subprocess.run(
                ["pw-dump"],
                capture_output=True,
                text=True,
                check=True,
                timeout=5,
            )

            objects = json.loads(result.stdout)

        except (
            OSError,
            subprocess.SubprocessError,
            json.JSONDecodeError,
        ) as exc:
            raise SessionError("Unable to inspect PipeWire.") from exc

        nodes = []

        for obj in objects:
            if obj.get("type") != "PipeWire:Interface:Node":
                continue

            props = obj.get("info", {}).get("props", {})

            if (
                props.get("node.name") == "gamescope"
                and props.get("media.class") == "Video/Source"
            ):
                nodes.append(obj["id"])

        if not nodes:
            raise SessionError("Gamescope video source not found.")

        if len(nodes) > 1:
            raise SessionError("Multiple Gamescope video sources found.")

        return nodes[0]

    def validate(self) -> None:
        """Verify that the discovered session is still available."""

        try:
            process = psutil.Process(self.pid)

        except psutil.NoSuchProcess as exc:
            raise SessionError("Gamescope is no longer running.") from exc

        if not self._is_headless_gamescope(process):
            raise SessionError("The Gamescope process is no longer valid.")

        if self._find_display() != self.display:
            raise SessionError("Gamescope XWayland display has changed.")

        try:
            connection = display.Display(self.display)

            try:
                connection.sync()
            finally:
                connection.close()

        except Exception as exc:
            raise SessionError(f"Cannot connect to display {self.display}.") from exc

        if self._find_pipewire_node() != self.pipewire_node:
            raise SessionError("Gamescope PipeWire node has changed.")


if __name__ == "__main__":
    try:
        session = GameSession.discover()

        print("Gamescope session discovered:")
        print(f"  PID:           {session.pid}")
        print(f"  XWayland:      {session.display}")
        print(f"  PipeWire node: {session.pipewire_node}")

    except SessionError as exc:
        raise SystemExit(f"Session error: {exc}")
