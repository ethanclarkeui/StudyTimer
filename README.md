StudyTimer

一个简单的命令行学习计时器，用于记录番茄钟式的学习/休息会话，并将历史数据保存在本地 JSON 文件中，支持基础的日报/周报统计。

特性
- 开始/结束会话（学习或休息）
- 可选主题标签（如：math、cs、writing）
- 本地 JSON 持久化
- 简单统计（今天、本周汇总）
- 纯 CLI，无需运行服务

快速开始
- 依赖：Python 3.9+
- 运行：`python3 -m studytimer start study --tag math --minutes 25`
- 结束：`python3 -m studytimer end`
- 统计：`python3 -m studytimer report --today --week`

目录结构
- studytimer/__init__.py
- studytimer/cli.py
- studytimer/core.py
- studytimer/storage.py
- tests/test_basic.py

使用示例
- 开始学习：`python3 -m studytimer study --tag algo --minutes 30`
- 结束当前：`python3 -m studytimer end`
- 查看今日与本周：`python3 -m studytimer report --today --week`

注意
- 该项目为个人练习性质，未做严格的异常处理与跨平台适配。

小贴士
- 用 `STUDYTIMER_HOME` 环境变量自定义数据目录
- 在仓库本地默认写入 `.studytimer/sessions.json`
