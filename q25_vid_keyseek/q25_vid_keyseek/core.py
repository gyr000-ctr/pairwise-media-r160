"""关键帧定位索引（初始未实现，仅标准库）。"""


class KeyframeIndex:
    """关键帧定位索引"""

    def __init__(self, positions, max_gap=None):
        """关键帧位置序列与可选间距阈值"""
        raise NotImplementedError

    def count(self):
        """关键帧总数"""
        raise NotImplementedError

    def seek(self, frame):
        """不大于 frame 的最近关键帧"""
        raise NotImplementedError

    def span(self, lo, hi):
        """落在 [lo, hi) 内的关键帧个数"""
        raise NotImplementedError

    def gaps(self):
        """间距超过阈值的相邻关键帧对"""
        raise NotImplementedError
