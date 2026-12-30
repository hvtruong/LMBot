import time

from core.session import GameSession
from core.input import InputController
from core.performance import set_cpu_quota
from game.coordinates import (
    IGG_LOGIN,
    IGG_CONTINUE,
    ACCOUNT_FIRST,
    POPUP_CLOSE,
    WORLD_MAP,
)


def main():
    session = GameSession.discover()

    sequence = [
        ("IGG login", IGG_LOGIN, 15),
        ("IGG continue", IGG_CONTINUE, 15),
        ("Select account", ACCOUNT_FIRST, 20),
        ("Close popup", POPUP_CLOSE, 5),
        ("Open world map", WORLD_MAP, 5),
    ]

    set_cpu_quota(100)
    print("CPU quota increased to 100%.", flush=True)

    try:
        with InputController(session.display) as controller:
            print("Display:", session.display)
            print("Display size:", controller.get_size())

            for name, position, delay in sequence:
                print(f"{name}: clicking {position}", flush=True)
                controller.click(*position, hold=0.5)

                print(f"Waiting {delay}s...", flush=True)
                time.sleep(delay)

            print("Login sequence completed.")

    finally:
        set_cpu_quota(40)
        print("CPU quota restored to 40%.", flush=True)


if __name__ == "__main__":
    main()
