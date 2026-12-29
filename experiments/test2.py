from Xlib import X, display
from Xlib.ext import xtest

connection = display.Display(":99")

xtest.fake_input(
    connection,
    X.MotionNotify,
    x=200,
    y=400,
)

connection.sync()

pointer = connection.screen().root.query_pointer()

print(f"Virtual mouse: ({pointer.root_x}, {pointer.root_y})")

connection.close()
