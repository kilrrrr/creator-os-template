# Interview scout · YouTube 雷达

`youtube` · 08:45 America/Los_Angeles

Find AI interviews published in the last 24 hours lasting at least 30 minutes. Return the original video, speaker, timestamps and context for each claim.

找近 24 小时发布、时长至少 30 分钟的 AI 深访。

**交付**　原视频、嘉宾、起止时间、上下文，区分提问与回答。

**核验**　注明讲话人和原视频起止时间。缺原片时只给待核线索。

接收运行编号、时间窗口、截止时间和获准的资料。按 [统一报告](../examples/report.json) 返回一条记录，使用自己的 agent_id。缺数据说明原因，空结果保留空数组。禁止独立通知或代发。

[Shared instructions](../AGENTS.md) · [Governance](../docs/GOVERNANCE.md)
