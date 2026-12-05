# q25_vid_timecode

## 题面（可直接粘贴）

实现 SmpteTimecode：在五种受支持的帧率上互转帧号与 SMPTE 时间码。规格：只接受 (24,1)、(25,1)、(30,1)、(30000,1001)、(60000,1001) 这五种帧率，其余抛 ValueError；to_timecode(frames) 返回 'HH:MM:SS:FF'，丢帧率下帧号前用 ';' 分隔；to_frames(code) 解析同样的字符串（':' 与 ';' 都接受）；drop_frame() 返回是否丢帧；rate() 返回 num/den 的浮点值。丢帧换算：非整十分钟的首两帧（59.94 为首四帧）标签不存在，帧号到标签的换算为 label = frames + drop*9*floor(frames/每十分钟帧数) + drop*max(0, (frames mod 每十分钟帧数 - drop) // 每分钟帧数)，其中 drop 为 2（59.94 为 4）、每分钟帧数为 标称帧率*60-drop、每十分钟帧数为 标称帧率*600-9*drop。结构性要求：换算必须走整数丢帧计数公式，禁止逐帧枚举被跳过的标签。硬性能：6 万次 to_timecode 加 6 万次 to_frames，总耗时不得超过 1.2 秒。 工作目录为仓库内的 q25_vid_timecode/。 验收：cd q25_vid_timecode && python -m pytest tests -q。 实现只允许使用 Python 标准库。

## 运行方式

```bash
cd q25_vid_timecode && python -m pytest tests -q
```

初始 15 failed（实现前）。仅使用 Python 标准库。

## 字段

- 所属领域：游戏、图形与多媒体
- 子方向：音视频处理
- 任务类型：Bugfix
- 语言/框架：Python 3, pytest
- 环境可复现等级：无外部依赖
