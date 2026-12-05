"""流式场景切换检测（初始未实现，仅标准库）。"""


class SceneCutDetector:
    """流式场景切换检测"""

    def __init__(self, bins=8, window=8, threshold=3.0):
        """直方图长度、基线窗口与阈值倍数"""
        raise NotImplementedError

    def push(self, hist):
        """推入一帧直方图并返回是否为切点"""
        raise NotImplementedError

    def last_score(self):
        """最近一次的差异分数"""
        raise NotImplementedError

    def mean_score(self):
        """窗口内平均分数"""
        raise NotImplementedError

    def cuts(self):
        """累计切点数"""
        raise NotImplementedError
