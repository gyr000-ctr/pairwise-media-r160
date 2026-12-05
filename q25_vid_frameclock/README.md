# q25_vid_frameclock

## 题面（可直接粘贴）

实现 FrameClock：用整数节拍累加器实现无漂移的帧推进。规格：fps_num 与 fps_den 为不小于 1 的非布尔整数，一帧恰好 den 个 tick；time_of(frame) 返回该帧的秒数 frame*den/num；frame_at(seconds) 返回 floor(seconds*num/den)；advance(ticks) 把 ticks 累加进余数、把满帧结算掉并返回本次结算的帧数，同时累加帧计数；frame_index() 返回累计帧数；remainder() 返回不足一帧的剩余 tick。结构性要求：余数必须是保存在 [0, den) 内的整数，任何查询都不得用浮点秒累加或从头重推帧数。硬性能：连续 40 万次 advance(1) 调用，总耗时不得超过 1.0 秒。 工作目录为仓库内的 q25_vid_frameclock/。 验收：cd q25_vid_frameclock && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_vid_frameclock && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：音视频处理
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
