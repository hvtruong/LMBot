from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import cv2
import numpy as np


@dataclass(frozen=True)
class Match:
    x: int
    y: int
    width: int
    height: int
    score: float

    @property
    def center(self) -> tuple[int, int]:
        return (
            self.x + self.width // 2,
            self.y + self.height // 2,
        )

    @property
    def bounds(self) -> tuple[int, int, int, int]:
        return (
            self.x,
            self.y,
            self.x + self.width,
            self.y + self.height,
        )


class TemplateMatcher:

    def __init__(self, grayscale: bool = True):
        self.grayscale = grayscale
        self._cache: dict[Path, np.ndarray] = {}

    def load(self, path: str | Path) -> np.ndarray:
        path = Path(path).resolve()

        if path not in self._cache:
            mode = cv2.IMREAD_GRAYSCALE if self.grayscale else cv2.IMREAD_COLOR

            template = cv2.imread(str(path), mode)

            if template is None:
                raise FileNotFoundError(path)

            self._cache[path] = template

        return self._cache[path]

    def _prepare(
        self,
        frame: np.ndarray,
        path: str | Path,
        region: tuple[int, int, int, int] | None,
    ):
        template = self.load(path)

        x, y = 0, 0

        if region is not None:
            x, y, x2, y2 = region

            if not (0 <= x < x2 <= frame.shape[1] and 0 <= y < y2 <= frame.shape[0]):
                raise ValueError("Invalid search region.")

            frame = frame[y:y2, x:x2]

        if self.grayscale and frame.ndim == 3:
            frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        h, w = template.shape[:2]

        if frame.shape[0] < h or frame.shape[1] < w:
            raise ValueError("Template exceeds search region.")

        return frame, template, x, y

    def find(
        self,
        frame: np.ndarray,
        path: str | Path,
        threshold: float = 0.85,
        region: tuple[int, int, int, int] | None = None,
    ) -> Match | None:

        frame, template, x, y = self._prepare(frame, path, region)

        result = cv2.matchTemplate(
            frame,
            template,
            cv2.TM_CCOEFF_NORMED,
        )

        _, score, _, location = cv2.minMaxLoc(result)

        if score < threshold:
            return None

        h, w = template.shape[:2]

        return Match(
            x=x + location[0],
            y=y + location[1],
            width=w,
            height=h,
            score=float(score),
        )

    def find_all(
        self,
        frame: np.ndarray,
        path: str | Path,
        threshold: float = 0.85,
        region: tuple[int, int, int, int] | None = None,
        max_matches: int = 100,
    ) -> list[Match]:

        frame, template, x, y = self._prepare(frame, path, region)

        result = cv2.matchTemplate(
            frame,
            template,
            cv2.TM_CCOEFF_NORMED,
        )

        h, w = template.shape[:2]
        matches = []

        for _ in range(max_matches):
            _, score, _, location = cv2.minMaxLoc(result)

            if score < threshold:
                break

            px, py = location

            matches.append(
                Match(
                    x=x + px,
                    y=y + py,
                    width=w,
                    height=h,
                    score=float(score),
                )
            )

            # Suppress nearby overlapping detections.
            x1 = max(0, px - w // 2)
            y1 = max(0, py - h // 2)
            x2 = min(result.shape[1], px + w // 2 + 1)
            y2 = min(result.shape[0], py + h // 2 + 1)

            result[y1:y2, x1:x2] = -1

        return matches

    def verify(
        self,
        frame: np.ndarray,
        path: str | Path,
        position: tuple[int, int],
        threshold: float = 0.85,
        tolerance: int = 3,
    ) -> bool:

        template = self.load(path)
        h, w = template.shape[:2]

        cx, cy = position

        x1 = max(0, cx - w // 2 - tolerance)
        y1 = max(0, cy - h // 2 - tolerance)
        x2 = min(
            frame.shape[1],
            cx - w // 2 + w + tolerance,
        )
        y2 = min(
            frame.shape[0],
            cy - h // 2 + h + tolerance,
        )

        if x2 - x1 < w or y2 - y1 < h:
            return False

        return (
            self.find(
                frame,
                path,
                threshold=threshold,
                region=(x1, y1, x2, y2),
            )
            is not None
        )

    def clear_cache(self) -> None:
        self._cache.clear()
