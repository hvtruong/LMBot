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
        cv2.imwrite("experiments/before_keyboard.png", capture.get_frame())

        controller.press("esc")
        time.sleep(2)

        cv2.imwrite("experiments/after_keyboard.png", capture.get_frame())

        print("Keyboard test completed.")


if __name__ == "__main__":
    main()
