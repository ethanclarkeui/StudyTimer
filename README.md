StudyTimer

一个简单的命令行学习计时器，用于记录番茄钟式的学习/休息会话，并将历史数据保存在本地 JSON 文件中，支持基础的日报/周报统计。

特性
- 开始/结束会话（学习或休息）
- 可选主题标签（如：math、cs、writing）
- 本地 JSON 持久化
- 简单统计（今天、本周汇总）
- 纯 CLI，无需运行服务

快速开始
- 安装：无需安装，直接使用 `python3` 运行
- 运行：`python3 -m studytimer start --tag math --minutes 25`
- 查看统计：`python3 -m studytimer report --today`

目录结构
- studytimer/__init__.py
- studytimer/cli.py
- studytimer/core.py
- studytimer/storage.py
- tests/test_basic.py

注意
- 该项目为个人练习性质，未做严格的异常处理与跨平台适配。

