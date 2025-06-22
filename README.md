# EcoEcho

EcoEcho 是一个命令行小工具，帮你跟踪与复用日常“环保习惯”（如：带水杯、垃圾分类、步行通勤等），并生成每周简要的节能减排报告。目标是做一个个人练手项目，逐步完善功能。

- 记录习惯与打卡
- 统计本周/本月碳减排的粗略估算
- 以本地 JSON 文件作为存储（后续可能换成 SQLite）
- 提供简单的 CLI：`eco add`, `eco done`, `eco stat`


## 快速开始

```bash
./eco add 垃圾分类 0.2
./eco done 垃圾分类 1 --note 小区站点
./eco stat --days 14
```
