import time

import cv2

from core.session import GameSession
from core.capture import CaptureController
from core.input import InputController


def main():
    session = GameSession.discover()

    with (
        CaptureController(session.pipewire_node) as capture,
        InputController(session.display) as controller,
    ):
        controller.move(800, 450)

        cv2.imwrite("experiments/before_scroll.png", capture.get_frame())

        controller.scroll(-50)
        time.sleep(2)

        cv2.imwrite("experiments/after_scroll.png", capture.get_frame())

        print("Scroll completed.")


if __name__ == "__main__":
    main()
