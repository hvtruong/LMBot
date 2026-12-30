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
        cv2.imwrite("/tmp/before.png", capture.get_frame())

        controller.drag(
            220,
            90,
            100,
            90,
            duration=1.0,
            steps=20,
        )

        time.sleep(2)

        cv2.imwrite("/tmp/after.png", capture.get_frame())


if __name__ == "__main__":
    main()
