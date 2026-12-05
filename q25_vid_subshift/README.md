# q25_vid_subshift

## 题面（可直接粘贴）

实现 SubtitleShift：对字幕时间轴做整体缩放、平移与最短时长修正。规格：offset 为有限秒数，scale 为正有限数，min_duration 为非负有限数；remap(t) 返回 max(0, t*scale+offset)；apply(cues) 接受 (start, end, text) 序列，逐个重映射、把时长不足 min_duration 的条目拉到 min_duration、丢弃时长为零的条目，返回按 (start, end, text) 升序排列的新列表；overlaps(cues) 返回重映射排序后相邻条目时间重叠的对数；span(cues) 返回 (最早起点, 最晚终点)，空列表返回 None。结构性要求：先重映射再一次性排序，重叠检测必须在排序后单趟相邻比较完成，禁止两两比较。硬性能：5 万条字幕上执行 apply 与 overlaps 各一次，总耗时不得超过 1.2 秒。 工作目录为仓库内的 q25_vid_subshift/。 验收：cd q25_vid_subshift && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_vid_subshift && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：音视频处理
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
