# Governance · Who can do what

| Step | Authority | Stop condition |
| --- | --- | --- |
| Intake | Each specialist writes its own report | Wrong identity, missing permissions or stale sources |
| Selection | Maestro groups sources and proposes topics | Evidence missing or score below threshold |
| Review | Separate reviewer records the verdict on one version | Unavailable reviewer means REVIEW |
| Delivery | One authorized private sender per owner and local date | Existing receipt or uncertain delivery |
| Publication | Human only | No automatic external actions |

A confirmed fact needs an original source and context. Use `estimated` for estimates and `to_verify` for untested claims. Unknown numbers stay null. A proposed experiment may be recommended as a question. Never state its outcome in advance.

**Ranking.** Score fit, originality, feasibility, timing, history and lasting value from 0 to 5. Use the [configured weights](../config/profile.example.json). Require the first three dimensions and at least 70% coverage. Divide the weighted sum by five times the known weight and multiply by 100. The primary needs 75, the backup 65. Break ties by evidence strength, then effort. Keep reasons with each score.

**Independent review.** PASS sends the exact version for human consideration. REVIEW requests verification. BLOCK freezes the item. The reviewer can log concerns directly to an owner-visible record. Surface urgent risks at the top of the next brief. Keep the original review when correcting a mistake.

**Delivery.** A real deployment needs a durable unique key per owner and brief date, a single sender and a delivery receipt. Reconcile unknown outcomes before retrying. Without a delivery adapter the brief stays a draft.

**Privacy.** Keep credentials, analytics, notes and payment details outside the public repository. File names and Git exclusions do not enforce access control. Minimize access and redact personal data before sharing examples.

See the [operating guide](Creator-OS-Personal.md) for failure cases and storage conventions.
