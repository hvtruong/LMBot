from pathlib import Path

import cv2
import matplotlib.pyplot as plt
from matplotlib.widgets import RectangleSelector

from core.session import GameSession
from core.capture import CaptureController

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TEMPLATE_DIR = PROJECT_ROOT / "assets" / "templates"


def main():
    session = GameSession.discover()

    with CaptureController(session.pipewire_node) as capture:
        frame = capture.get_frame()

    height, width = frame.shape[:2]
    selection = None

    fig, ax = plt.subplots(figsize=(14, 8))

    ax.imshow(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    ax.set_title("Select a region, then press Enter")

    def on_select(start, end):
        nonlocal selection

        x1, x2 = sorted([round(start.xdata), round(end.xdata)])
        y1, y2 = sorted([round(start.ydata), round(end.ydata)])

        x1 = max(0, x1)
        y1 = max(0, y1)
        x2 = min(width, x2)
        y2 = min(height, y2)

        selection = (x1, y1, x2, y2)

        print(f"Region: {selection}")
        print(f"Size: {x2 - x1} x {y2 - y1}")
        print(f"Center: ({(x1 + x2) // 2}, {(y1 + y2) // 2})")

    def on_key(event):
        if event.key == "enter" and selection is not None:
            plt.close(fig)

    selector = RectangleSelector(
        ax,
        on_select,
        useblit=True,
        button=[1],
        minspanx=5,
        minspany=5,
        spancoords="pixels",
        interactive=True,
    )

    fig.canvas.mpl_connect("key_press_event", on_key)

    plt.show()

    if selection is None:
        print("No region selected.")
        return

    x1, y1, x2, y2 = selection
    template = frame[y1:y2, x1:x2]

    name = input("Template name: ").strip()

    if not name:
        return

    path = TEMPLATE_DIR / name

    if path.suffix.lower() != ".png":
        path = path.with_suffix(".png")

    path.parent.mkdir(parents=True, exist_ok=True)

    if not cv2.imwrite(str(path), template):
        raise RuntimeError("Failed to save template.")

    print(f"Saved: {path}")


if __name__ == "__main__":
    main()
