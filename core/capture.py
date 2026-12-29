from __future__ import annotations

import cv2
import gi
import numpy as np

gi.require_version("Gst", "1.0")
gi.require_version("GstVideo", "1.0")

from gi.repository import Gst, GstVideo

Gst.init(None)


class CaptureError(RuntimeError):
    """Raised when frame capture fails."""


class CaptureController:
    """Capture game frames from a PipeWire video source."""

    def __init__(self, node_id: int):
        self.node_id = node_id
        self._closed = False

        pipeline_description = (
            f"pipewiresrc path={node_id} ! "
            "videoconvert ! "
            "video/x-raw,format=RGB ! "
            "appsink name=sink "
            "max-buffers=1 drop=true sync=false"
        )

        try:
            self._pipeline = Gst.parse_launch(pipeline_description)
        except Exception as exc:
            raise CaptureError("Failed to create capture pipeline.") from exc

        self._sink = self._pipeline.get_by_name("sink")

        result = self._pipeline.set_state(Gst.State.PLAYING)

        if result == Gst.StateChangeReturn.FAILURE:
            self.close()
            raise CaptureError("Failed to start capture pipeline.")

    def get_frame(self, timeout: float = 5.0) -> np.ndarray:
        """Return the latest available frame in BGR format."""

        if self._closed:
            raise CaptureError("Capture controller is closed.")

        if timeout <= 0:
            raise ValueError("Timeout must be positive.")

        sample = self._sink.emit(
            "try-pull-sample",
            int(timeout * Gst.SECOND),
        )

        if sample is None:
            self._check_error()
            raise CaptureError("Timed out waiting for a frame.")

        buffer = sample.get_buffer()
        caps = sample.get_caps()

        info = GstVideo.VideoInfo.new_from_caps(caps)

        stride = info.stride[0]
        offset = info.offset[0]

        meta = GstVideo.buffer_get_video_meta(buffer)

        if meta is not None:
            stride = meta.stride[0]
            offset = meta.offset[0]

        data = buffer.extract_dup(0, buffer.get_size())

        frame = np.ndarray(
            shape=(info.height, info.width, 3),
            dtype=np.uint8,
            buffer=data,
            offset=offset,
            strides=(stride, 3, 1),
        )

        return cv2.cvtColor(frame, cv2.COLOR_RGB2BGR)

    def _check_error(self) -> None:
        bus = self._pipeline.get_bus()

        message = bus.pop_filtered(Gst.MessageType.ERROR | Gst.MessageType.EOS)

        if message is None:
            return

        if message.type == Gst.MessageType.ERROR:
            error, debug = message.parse_error()

            raise CaptureError(f"GStreamer error: {error.message}\n{debug}")

        if message.type == Gst.MessageType.EOS:
            raise CaptureError("Capture stream has ended.")

    def close(self) -> None:
        """Release capture resources."""

        if not self._closed:
            self._pipeline.set_state(Gst.State.NULL)
            self._closed = True

    def __enter__(self) -> CaptureController:
        return self

    def __exit__(self, exc_type, exc_value, traceback):
        self.close()
