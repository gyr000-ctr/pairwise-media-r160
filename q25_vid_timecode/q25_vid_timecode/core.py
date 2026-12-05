"""SMPTE 时间码换算（初始未实现，仅标准库）。"""


class SmpteTimecode:
    """SMPTE 时间码换算"""

    def __init__(self, fps_num, fps_den):
        """只接受五种受支持的有理帧率"""
        raise NotImplementedError

    def to_timecode(self, frames):
        """帧号转 HH:MM:SS:FF 字符串"""
        raise NotImplementedError

    def to_frames(self, code):
        """时间码字符串转帧号"""
        raise NotImplementedError

    def drop_frame(self):
        """是否丢帧率"""
        raise NotImplementedError

    def rate(self):
        """帧率的浮点值"""
        raise NotImplementedError
