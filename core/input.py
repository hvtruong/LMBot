from __future__ import annotations

import time

from Xlib import X, XK, display
from Xlib.ext import xtest


class InputError(RuntimeError):
    """Raised when virtual input fails."""


class InputController:
    """Control mouse and keyboard input on an X11 display."""

    BUTTONS = {
        "left": 1,
        "middle": 2,
        "right": 3,
    }

    KEY_ALIASES = {
        "enter": "Return",
        "esc": "Escape",
        "escape": "Escape",
        "backspace": "BackSpace",
        "tab": "Tab",
        "space": "space",
        "shift": "Shift_L",
        "ctrl": "Control_L",
        "alt": "Alt_L",
        "up": "Up",
        "down": "Down",
        "left": "Left",
        "right": "Right",
        "delete": "Delete",
        "home": "Home",
        "end": "End",
    }

    def __init__(self, display_name: str):
        self.display_name = display_name
        self._closed = False
        self._pressed_buttons: set[int] = set()
        self._pressed_keys: set[int] = set()

        try:
            self._display = display.Display(display_name)
        except Exception as exc:
            raise InputError(f"Cannot connect to display {display_name}.") from exc

        if not self._display.has_extension("XTEST"):
            self._display.close()
            raise InputError("XTest extension is unavailable.")

        self._root = self._display.screen().root

    def _ensure_open(self) -> None:
        if self._closed:
            raise InputError("Input controller is closed.")

    def _button_code(self, button: str) -> int:
        if button not in self.BUTTONS:
            raise ValueError(f"Unsupported mouse button: {button}")

        return self.BUTTONS[button]

    def _keycode(self, key: str) -> int:
        name = self.KEY_ALIASES.get(key.lower(), key)

        keysym = XK.string_to_keysym(name)

        if not keysym:
            raise ValueError(f"Unsupported key: {key}")

        keycode = self._display.keysym_to_keycode(keysym)

        if not keycode:
            raise InputError(f"No keycode found for {key}.")

        return keycode

    # --------------------------------------------------
    # Mouse
    # --------------------------------------------------

    def get_position(self) -> tuple[int, int]:
        """Return the virtual pointer position."""

        self._ensure_open()

        pointer = self._root.query_pointer()

        return pointer.root_x, pointer.root_y

    def get_size(self) -> tuple[int, int]:
        """Return the virtual display dimensions."""

        self._ensure_open()

        geometry = self._root.get_geometry()

        return geometry.width, geometry.height

    def move(self, x: int, y: int) -> None:
        """Move the virtual pointer to an absolute coordinate."""

        self._ensure_open()

        width, height = self.get_size()

        if not (0 <= x < width and 0 <= y < height):
            raise ValueError(
                f"Coordinate ({x}, {y}) is outside " f"the {width}x{height} display."
            )

        xtest.fake_input(
            self._display,
            X.MotionNotify,
            x=int(x),
            y=int(y),
            root=self._root,
        )

        self._display.sync()

    def mouse_down(self, button: str = "left") -> None:
        """Press and hold a mouse button."""

        self._ensure_open()

        code = self._button_code(button)

        xtest.fake_input(
            self._display,
            X.ButtonPress,
            code,
        )

        self._pressed_buttons.add(code)
        self._display.sync()

    def mouse_up(self, button: str = "left") -> None:
        """Release a mouse button."""

        self._ensure_open()

        code = self._button_code(button)

        xtest.fake_input(
            self._display,
            X.ButtonRelease,
            code,
        )

        self._pressed_buttons.discard(code)
        self._display.sync()

    def click(
        self,
        x: int | None = None,
        y: int | None = None,
        button: str = "left",
        hold: float = 0.05,
    ) -> None:
        """Click at a coordinate or the current pointer position."""

        if (x is None) != (y is None):
            raise ValueError("Both x and y must be provided.")

        if hold < 0:
            raise ValueError("Hold duration cannot be negative.")

        if x is not None and y is not None:
            self.move(x, y)

        self.mouse_down(button)

        try:
            time.sleep(hold)
        finally:
            self.mouse_up(button)

    def double_click(
        self,
        x: int,
        y: int,
        interval: float = 0.1,
    ) -> None:
        """Double-click a coordinate."""

        if interval < 0:
            raise ValueError("Interval cannot be negative.")

        self.click(x, y)
        time.sleep(interval)
        self.click()

    def drag(
        self,
        x1: int,
        y1: int,
        x2: int,
        y2: int,
        duration: float = 0.4,
        steps: int = 20,
        button: str = "left",
    ) -> None:
        """Drag the pointer between two coordinates."""

        if duration < 0:
            raise ValueError("Duration cannot be negative.")

        if steps < 1:
            raise ValueError("Steps must be positive.")

        width, height = self.get_size()

        if not (0 <= x2 < width and 0 <= y2 < height):
            raise ValueError("Drag destination is outside the display.")

        self.move(x1, y1)
        self.mouse_down(button)

        try:
            for i in range(1, steps + 1):
                fraction = i / steps

                x = round(x1 + (x2 - x1) * fraction)
                y = round(y1 + (y2 - y1) * fraction)

                self.move(x, y)
                time.sleep(duration / steps)

        finally:
            self.mouse_up(button)

    def scroll(
        self,
        amount: int,
        interval: float = 0.05,
    ) -> None:
        """Scroll up for positive values and down for negative values."""

        self._ensure_open()

        if interval < 0:
            raise ValueError("Interval cannot be negative.")

        if amount == 0:
            return

        button = 4 if amount > 0 else 5

        for _ in range(abs(amount)):
            xtest.fake_input(self._display, X.ButtonPress, button)

            xtest.fake_input(self._display, X.ButtonRelease, button)

            self._display.sync()
            time.sleep(interval)

    # --------------------------------------------------
    # Keyboard
    # --------------------------------------------------

    def key_down(self, key: str) -> None:
        """Press and hold a keyboard key."""

        self._ensure_open()

        code = self._keycode(key)

        xtest.fake_input(self._display, X.KeyPress, code)

        self._pressed_keys.add(code)
        self._display.sync()

    def key_up(self, key: str) -> None:
        """Release a keyboard key."""

        self._ensure_open()

        code = self._keycode(key)

        xtest.fake_input(self._display, X.KeyRelease, code)

        self._pressed_keys.discard(code)
        self._display.sync()

    def press(
        self,
        key: str,
        hold: float = 0.05,
    ) -> None:
        """Press and release a keyboard key."""

        if hold < 0:
            raise ValueError("Hold duration cannot be negative.")

        self.key_down(key)

        try:
            time.sleep(hold)
        finally:
            self.key_up(key)

    def hotkey(self, *keys: str) -> None:
        """Press a combination of keyboard keys."""

        pressed = []

        try:
            for key in keys:
                self.key_down(key)
                pressed.append(key)

            time.sleep(0.05)

        finally:
            for key in reversed(pressed):
                self.key_up(key)

    # --------------------------------------------------
    # Resource management
    # --------------------------------------------------

    def close(self) -> None:
        """Release held inputs and close the X11 connection."""

        if self._closed:
            return

        try:
            for code in self._pressed_buttons:
                xtest.fake_input(self._display, X.ButtonRelease, code)

            for code in self._pressed_keys:
                xtest.fake_input(self._display, X.KeyRelease, code)

            self._display.sync()

        finally:
            self._display.close()
            self._closed = True
            self._pressed_buttons.clear()
            self._pressed_keys.clear()

    def __enter__(self) -> InputController:
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
