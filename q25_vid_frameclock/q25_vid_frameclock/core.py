"""整数节拍帧时钟（初始未实现，仅标准库）。"""


class FrameClock:
    """整数节拍帧时钟"""

    def __init__(self, fps_num, fps_den):
        """有理帧率，一帧恰好 den 个 tick"""
        raise NotImplementedError

    def time_of(self, frame):
        """帧号对应的秒数"""
        raise NotImplementedError

    def frame_at(self, seconds):
        """秒数对应的帧号（向下取整）"""
        raise NotImplementedError

    def advance(self, ticks):
        """推进 tick 并返回本次结算的帧数"""
        raise NotImplementedError

    def frame_index(self):
        """累计帧数"""
        raise NotImplementedError

    def remainder(self):
        """不足一帧的剩余 tick"""
        raise NotImplementedError
