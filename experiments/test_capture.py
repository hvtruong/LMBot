from mss import MSS

with MSS(display=":2") as sct:
    filename = sct.shot(output="gamescope_screen.png")
    print(f"Screenshot saved: {filename}")
