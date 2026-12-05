# q25_vid_keyseek

## 题面（可直接粘贴）

实现 KeyframeIndex：把关键帧位置整理成有序数组并提供快速定位、区间计数与间距体检。规格：positions 是任意顺序的帧号序列，构造时升序去重；max_gap 为可选的正整数阈值；seek(frame) 返回不大于 frame 的最近关键帧，不存在时抛 ValueError；span(lo, hi) 返回落在 [lo, hi) 内的关键帧个数；count() 返回关键帧总数；gaps() 返回相邻间距大于 max_gap 的 (前, 后) 对，未设阈值时抛 ValueError。结构性要求：所有查询必须走有序数组上的二分定位，禁止从头线性扫描。硬性能：10 万个关键帧上执行 20 万次 seek 与 span 混合查询，总耗时不得超过 1.2 秒。 工作目录为仓库内的 q25_vid_keyseek/。 验收：cd q25_vid_keyseek && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_vid_keyseek && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：音视频处理
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
