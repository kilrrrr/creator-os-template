<div align="center">

<img src="assets/mark.svg" width="78" alt="Creator OS">

# Creator OS

**11 个专职 Agent，1 份晨报。你决定今天写什么。**

[![Roles](https://img.shields.io/badge/roles-11%20%2B%201-176452)](agents/README.md)
[![Demo](https://img.shields.io/badge/demo-offline-264653)](scripts/demo.py)
[![Publishing](https://img.shields.io/badge/publishing-human%20only-996209)](docs/GOVERNANCE.md)

[English](README.md) · [简体中文](README.zh-CN.md) · [简报示例](examples/brief.zh-CN.md) · [角色目录](agents/README.md) · [完整架构](docs/Creator-OS-Personal.md) · [AGENTS.md](AGENTS.md)

</div>

![A sample morning brief comparing two ReplyLens experiments](assets/brief.svg)

今天有 35 分钟，做一次排序对照实验。只有 10 分钟，录一段功能演示。证据不够，就先不发。

Creator OS 给独立运营英文 X 账号的创作者用。五路选题、互动机会、账号复盘和商业待办，由一个总控汇成一份中文简报。默认北京时间 07:15 截止，07:30 汇报。每个自然日最多主动通知一次。

## 本地试跑

下载仓库，在根目录用 Python 3.9 或更新版本运行以下命令。仅使用标准库，演示不联网。

```bash
python scripts/demo.py
python scripts/check.py
```

示例数据来自两条模拟的 ReplyLens 测试计划。A 得 88.0 分，B 得 70.7 分，已知权重各占 75%。这两个数字衡量选题优先级，实验结果尚未产生。

```mermaid
flowchart TD
    A["五路选题材料"] --> D["归并事件与核对来源"]
    B["单帖复盘和趋势"] --> E["评估价值与可用时间"]
    D --> E
    E --> F["独立审核"]
    C["互动与商业待办"] --> F
    F --> G["总控生成一份简报"]
    G --> H["本人选择或跳过"]
    H --> I["按需起草与复核"]
    I --> J["本人发布或搁置"]
    J --> B
```

## 把它交给你的 Agent

1. 让主 Agent 先读 [AGENTS.md](AGENTS.md) 和[中文运行手册](docs/Creator-OS-Personal.md)。只有一个助手时，可以逐项处理 11 个职责。
2. 将 [profile.example.json](config/profile.example.json) 复制到本地私有的 `config/profile.json`，调整账号、语言和时间。演示固定读取公开样例。
3. 用[输入样例](examples/report.json)交接，一条简报配一份[内部索引](examples/brief-index.json)。选择 A 或 B 只会启动准备工作。你决定是否发布。

## 运行边界

这里提供角色卡、流程、[审核规则](docs/GOVERNANCE.md)和离线评分演示。实际采集、持久存储、定时投递需要另外接入。没有账号权限时保留数据缺口。没有投递能力时保存草稿。

架构参考 [Finance OS Template](https://github.com/oflicg/finance-os-template)，首页布局参考 [ReplyLens](https://github.com/kilrrrr/ReplyLens)。
