# q25_vid_scenecut

## 题面（可直接粘贴）

实现 SceneCutDetector：在视频帧流上用自适应阈值检测场景切换。规格：bins 为不小于 1 的非布尔整数直方图长度，window 为不小于 2 的非布尔整数基线窗口，threshold 为非负有限数；push(hist) 接受长度恰为 bins 的非负有限直方图，用与上一帧的总变差 0.5*Σ|Δ| 作为分数，返回本帧是否为切点；last_score() 返回最近一次分数；mean_score() 返回窗口内平均分；cuts() 返回累计切点数。判定规则：窗口未满时一律返回 False；窗口满后，当分数大于 mean+threshold*std 且分数大于 0 时判为切点，std 取窗口内分数的总体标准差。结构性要求：必须用定长环形缓冲加分数和、平方和增量维护窗口统计，单帧摊还 O(1)，禁止每帧重扫整个窗口。硬性能：连续 push 6 万帧四维直方图（window=256），总耗时不得超过 1.2 秒。 工作目录为仓库内的 q25_vid_scenecut/。 验收：cd q25_vid_scenecut && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_vid_scenecut && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：音视频处理
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
