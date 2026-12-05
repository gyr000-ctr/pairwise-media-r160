"""字幕时间轴平移缩放（初始未实现，仅标准库）。"""


class SubtitleShift:
    """字幕时间轴平移缩放"""

    def __init__(self, offset=0.0, scale=1.0, min_duration=0.0):
        """秒偏移、缩放因子与最短时长"""
        raise NotImplementedError

    def remap(self, t):
        """单个时刻重映射并夹到非负"""
        raise NotImplementedError

    def apply(self, cues):
        """整批重映射、拉长并按时间排序"""
        raise NotImplementedError

    def overlaps(self, cues):
        """重映射后相邻条目重叠的对数"""
        raise NotImplementedError

    def span(self, cues):
        """重映射后的 (最早起点, 最晚终点)"""
        raise NotImplementedError
