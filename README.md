# Product Management Skills

Nine open-source **Agent Skills** for Product Managers, Designers, and QA that take a digital product from business requirements to UAT. Each skill consumes the previous skill's output, so IDs stay traceable end to end:

```text
UR → PR/BR → SCR/ELM → EV → Story → Jira issue → TC
```

![Workflow](docs/workflow.png)

> **Language note:** The skill instructions and generated documents are written in **Bahasa Indonesia**, with standard English PM and engineering terms (PRD, Acceptance Criteria, Given-When-Then, dataLayer, Epic/Story/Subtask). The workflow, ID scheme, validators, and file formats work for any team; translating the `SKILL.md` and `references/` files is the main step to localize them.

## Skills

| # | Skill | Run by | Input | Output |
|---|---|---|---|---|
| 1 | [`urs-writer-docs`](skills/urs-writer-docs) | PM | Business needs (guided discovery) | URS `.md` + `.docx` |
| 2 | [`prd-writer-docs`](skills/prd-writer-docs) | PM | URS | PRD `.md` + `.docx` (Mermaid flowcharts, PR/BR IDs, Given-When-Then AC), Project Summary |
| 3 | [`handover-design-prototype`](skills/handover-design-prototype) | PM | URS + PRD | `HANDOVER.md` + `PROTOTYPE-PROMPT.md` for the design team |
| 4 | [`prototype-starter`](skills/prototype-starter) | Designer | Handover | HTML prototype inside a presentation shell (flows, demo scenarios, reset, changelog) |
| 5 | [`check-prototype-review`](skills/check-prototype-review) | Designer | Prototype code (+ Handover) | `PROTOTYPE-HANDBACK.md` (screens, interactions with ELM IDs, states, design findings) |
| 6 | [`tracking-plan-docs`](skills/tracking-plan-docs) | PM | Handback + PRD | GA4/GTM tracking plan `.md` + `.xlsx` (events, parameters, dataLayer spec, GTM tags/triggers/variables) |
| 7 | [`ticket-breakdown-docs`](skills/ticket-breakdown-docs) | PM | PRD (+ Handback, tracking plan) | Epic → Story → Subtask `.md` + `.csv` + `.xlsx` |
| 8 | [`uat-testcase-docs`](skills/uat-testcase-docs) | PM / QA | PRD + prototype code (+ Handback, tickets, tracking plan) | UAT form `.xlsx`: per-flow analysis, 11-category Negative Matrix, behavior gaps, results recap |
| 9 | [`jira-ticket-publisher`](skills/jira-ticket-publisher) | PM | Tickets from skill 7 | Jira issues via Atlassian MCP (dry run → approval → publish → verify), report + manifest |

Numbers follow the order the skills were built. In practice you run 1 → 7, then 9, then 8 (test cases are written during development).

## Example output

Want to see the results first? The [`examples/`](examples) folder contains one fictional initiative (**Program Reward Poin**, a points-for-vouchers loyalty feature) run through all nine skills: URS and PRD (`.md` + `.docx`), handover, a runnable prototype, handback, tracking plan (`.md` + `.xlsx`), tickets (`.md` + `.xlsx` + `.csv`), UAT (`.md` + `.xlsx`), and a simulated Jira publish report.

[![Prototype screens from the example](examples/program-reward-poin/04-prototype/screenshots/prototype-screens.png)](examples)

## Installation

Download the `.skill` packages from the **Releases** page, or zip a `skills/<skill-name>` folder yourself (the skill folder must sit at the root of the zip).

| Environment | How |
|---|---|
| **Claude (web / desktop / mobile)** | Customize → Skills → **+** → Create skill → **Upload a skill** → choose the `.skill`/`.zip` file. Repeat for each skill. Skills are saved to your account and available on every device signed in to it. Code execution / file creation must be enabled |
| **Claude Code** | Copy the skill folder to `~/.claude/skills/` (all projects) or `.claude/skills/` in a project repo |
| **Other agents that support the Agent Skill format (`SKILL.md`)** | Follow that platform's skill installation steps. Script and file support may vary |

Invoke a skill by name (`/prd-writer-docs`) or with a plain request ("create a PRD from this URS").

## Requirements

| Requirement | Used by |
|---|---|
| Python 3.9+ with `python-docx`, `openpyxl` (optional `Pillow`) | `.docx`/`.xlsx` builders and validators |
| `pandoc` | `urs-writer-docs` (.docx) |
| `@mermaid-js/mermaid-cli` (optional) | Flowchart images in the PRD `.docx`; without it diagrams stay as Mermaid text |
| Node.js ≥ 22 | `prototype-starter` (local server and tests) |
| Authenticated Atlassian MCP / connector | `jira-ticket-publisher` (without it the skill stops before any write and offers a CSV import instead) |

All scripts only read and write local files; there are no network calls except through an MCP connection you set up yourself.

## Example prompts

```text
"Help me write a URS for a new loyalty program"                      → urs-writer-docs
"Create a PRD from this URS"                                         → prd-writer-docs
"Prepare the design handover and prototype prompt"                   → handover-design-prototype
"Start a new prototype for the checkout flow"                        → prototype-starter
"Create a handback of this prototype for the PM"                     → check-prototype-review
"Build a GA4 tracking plan from the handback and PRD"                → tracking-plan-docs
"Break this PRD down into Epic, Story, and Subtask tickets"          → ticket-breakdown-docs
"Dry run publishing these tickets to Jira project ABC"               → jira-ticket-publisher
"Write UAT test cases from this PRD and prototype"                   → uat-testcase-docs
```

Prompts can be in English or Indonesian. All outputs are saved to your project's `product-docs/` folder.

## Principles shared by every skill

- **Grounded, no hallucination:** numbers, business rules, and system or vendor names come only from your documents or answers; anything unconfirmed is marked `[TBD]` / `[cek PM]`.
- **Step-by-step discovery, review before generating:** each skill shows a summary and asks for confirmation before writing files.
- **Traceability:** IDs from earlier skills are reused, never re-invented.
- **Automatic validation:** scripts check format, completeness, coverage, and rules (for example GA4 event-name limits, ticket hierarchy, credentials in test data).
- **Safe with external tools:** `jira-ticket-publisher` defaults to a dry run, requires explicit approval, prevents duplicates, and never deletes issues.

## Customization

| To change | How |
|---|---|
| Output folder | Replace `product-docs/` in the skill's `SKILL.md` and `references/` files |
| UAT form header for your organization | Add your form as `skills/uat-testcase-docs/assets/uat-form-template.xlsx` (sheets `Summary` + `TC_TEMPLATE`) or a logo as `assets/logo.png` |
| PRD/URS template to match your company form | Edit `references/*-template.md`; if PRD section numbers change, update the `PRD §…` references in the ticket, tracking plan, and UAT skills too |
| GA4 event naming conventions | `skills/tracking-plan-docs/references/naming-rules.md` |
| Standard PM/Design activities in tickets | `skills/ticket-breakdown-docs/references/standard-activities.md` |

## Limitations

- Skill instructions and generated documents are in Bahasa Indonesia.
- Outputs are working drafts; they still need review by PM, Engineering, QA, and the business owner.
- `jira-ticket-publisher` has been tested at the local-validation level; scenarios in its `tests/` folder that touch Jira are labeled **SIMULASI** (simulated). Run its acceptance checklist on a sandbox Jira project before using it in production.
- Skill behavior depends on the platform's capabilities (code execution, file access, connectors).

## Repository structure

```text
product-management-skills/
├── README.md
├── LICENSE
├── docs/
│   ├── workflow.png
│   └── workflow.svg
├── examples/
│   ├── README.md
│   └── program-reward-poin/   # 01-urs … 09-jira-publish
└── skills/
    ├── urs-writer-docs/
    ├── prd-writer-docs/
    ├── handover-design-prototype/
    ├── prototype-starter/
    ├── check-prototype-review/
    ├── tracking-plan-docs/
    ├── ticket-breakdown-docs/
    ├── uat-testcase-docs/
    └── jira-ticket-publisher/
```

## Contributing

Issues and pull requests are welcome. When you change a skill, check the skills that read its output (for example, PRD section numbers are referenced by the ticket, tracking plan, and UAT skills), and run that skill's validation script on the example before opening a PR.

## License

[MIT](LICENSE)
