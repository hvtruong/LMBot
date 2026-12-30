import time

from core.session import GameSession
from core.input import InputController


def main():
    session = GameSession.discover()

    print(f"Session: {session}")

    with InputController(session.display) as controller:
        print("Display size:", controller.get_size())
        print("Initial position:", controller.get_position())

        positions = [
            (100, 100),
            (800, 450),
            (1500, 800),
            (400, 300),
        ]

        for x, y in positions:
            controller.move(x, y)

            actual = controller.get_position()

            print(f"Target: {(x, y)}, Actual: {actual}")

            assert actual == (x, y), "Pointer position mismatch."

            time.sleep(0.5)

        print("All pointer movement tests passed.")


if __name__ == "__main__":
    main()
