import gi
import cv2
import numpy as np

gi.require_version("Gst", "1.0")
gi.require_version("GstVideo", "1.0")

from gi.repository import Gst

Gst.init(None)

pipeline = Gst.parse_launch(
    "pipewiresrc path=82 num-buffers=1 ! "
    "videoconvert ! "
    "pngenc ! "
    "appsink name=sink sync=false"
)

sink = pipeline.get_by_name("sink")

pipeline.set_state(Gst.State.PLAYING)

try:
    sample = sink.emit("try-pull-sample", 5 * Gst.SECOND)

    if sample is None:
        raise RuntimeError("No frame received.")

    buffer = sample.get_buffer()
    data = buffer.extract_dup(0, buffer.get_size())

    frame = cv2.imdecode(
        np.frombuffer(data, dtype=np.uint8),
        cv2.IMREAD_COLOR,
    )

    if frame is None:
        raise RuntimeError("Failed to decode frame.")

    print("Shape:", frame.shape)
    print("Mean:", frame.mean())
    print("Max:", frame.max())

    cv2.imwrite("experiments/capture.png", frame)

finally:
    pipeline.set_state(Gst.State.NULL)
