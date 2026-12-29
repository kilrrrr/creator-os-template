<div align="center">

<img src="assets/mark.svg" width="78" alt="Creator OS">

# Creator OS

**11 specialists. One morning brief. You decide what to write.**

[![Roles](https://img.shields.io/badge/roles-11%20%2B%201-176452)](agents/README.md)
[![Demo](https://img.shields.io/badge/demo-offline-264653)](scripts/demo.py)
[![Publishing](https://img.shields.io/badge/publishing-human%20only-996209)](docs/GOVERNANCE.md)

[English](README.md) · [简体中文](README.zh-CN.md) · [Sample brief](examples/brief.md) · [Roles](agents/README.md) · [Full guide · 中文](docs/Creator-OS-Personal.md) · [AGENTS.md](AGENTS.md)

</div>

![A sample morning brief comparing two ReplyLens experiments](assets/brief.svg)

Creator OS is a reference workflow for a solo creator running an English X account. It turns research, post reviews and business reminders into one private brief. Pick a 35-minute experiment, take the 10-minute fallback, or skip the day.

## Try it offline

Run from the repository root with Python 3.9+ and the standard library.

```bash
python scripts/demo.py
python scripts/check.py
```

The sample ranks two proposed ReplyLens experiments at **88.0** and **70.7** with **75%** coverage each. Both outcomes remain unknown. No login, network request or message delivery is involved.

## How it works

```mermaid
flowchart TD
  S["Five research feeds"] --> M["Merge and check sources"]
  P["Post reviews and trends"] --> R["Rank feasible ideas"]
  M --> R
  R --> Q["Independent review"]
  B["Replies and business deadlines"] --> Q
  Q --> D["One private brief"]
  D --> H{"Your choice"}
  H -->|A or B| T["Prepare a draft or test"]
  H -->|Skip| X["Archive"]
  T --> U["Human review and publication"]
  U --> P
```

| Start here | What you get |
| --- | --- |
| [Agent instructions](AGENTS.md) | A handoff contract for a single assistant or a team |
| [Role cards](agents/README.md) | Five research, two editorial, two analytics and two business roles, plus Maestro |
| [Profile](config/profile.example.json) | Language, timing, permissions and scoring defaults |
| [Report](examples/report.json) → [decision map](examples/brief-index.json) | A traceable link between an idea and the owner's choice |
| [Governance](docs/GOVERNANCE.md) | Evidence checks, independent review and delivery rules |

## Make it yours

Copy the sample profile to private `config/profile.json`. Give your coordinator [AGENTS.md](AGENTS.md) and the role cards. Start with manually imported reports. By default, the Chinese brief closes at 07:15 and is due at 07:30 in Asia/Shanghai. Only the owner publishes.

**Can I use one assistant?** Yes. Run the roles as separate tasks. If an independent reviewer is unavailable, reserve review for the human.

**Does cloning this send me a brief?** No. The demo only ranks sample inputs. Live collection, scheduling, storage and delivery need your own integrations. Keep real reports and private profiles out of Git.

## References

[Finance OS Template](https://github.com/oflicg/finance-os-template) inspired the separation of duties. [ReplyLens](https://github.com/kilrrrr/ReplyLens) inspired the page layout and the sample experiments.
