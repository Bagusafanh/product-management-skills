# Example Output

A complete, fictional end-to-end example. One initiative, **Program Reward Poin** (a points-for-vouchers loyalty feature) for a fictional shopping app called *TokoContoh* (Project ID `APP-2026-001`), is run through all nine skills in order. Every output was generated with the skill's own scripts and passes its validation, so you can see the results before installing anything.

All names, numbers, and systems in this example are **fictional**. Values marked `*` are dummy values, following the skills' convention. The documents themselves are in Bahasa Indonesia, the language the skills write in.

![Prototype screens](program-reward-poin/04-prototype/screenshots/prototype-screens.png)

## Contents by step

| # | Skill | Folder | Files | What to look at |
|---|---|---|---|---|
| 1 | `urs-writer-docs` | [01-urs](program-reward-poin/01-urs) | `URS_v0.2.md`, **`.docx`** | Business requirements UR-001…006, stakeholders, success metrics |
| 2 | `prd-writer-docs` | [02-prd](program-reward-poin/02-prd) | `PRD_v0.2.md`, **`.docx`**, `PROJECT-SUMMARY.md` | Feature requirements PR-xxx, business rules BR-xxx, 4 Mermaid flowcharts, Given-When-Then AC, URS → PRD coverage |
| 3 | `handover-design-prototype` | [03-handover](program-reward-poin/03-handover) | `HANDOVER.md`, `PROTOTYPE-PROMPT.md` | Initial screen inventory, demo scenarios DEMO-01…06, design change log |
| 4 | `prototype-starter` | [04-prototype](program-reward-poin/04-prototype) | Prototype project + screenshots | Runnable HTML prototype with a flow/scenario sidebar, reset, and Spec Mode |
| 5 | `check-prototype-review` | [05-handback](program-reward-poin/05-handback) | `PROTOTYPE-HANDBACK.md` | 13 interactions with ELM IDs, 9 states, demo coverage, design findings DF-01/DF-02 |
| 6 | `tracking-plan-docs` | [06-tracking-plan](program-reward-poin/06-tracking-plan) | `TRACKING-PLAN_v0.1.md`, **`.xlsx`** | 6 GA4 events, parameters, dataLayer spec, GTM tags/triggers/variables, QA checklist |
| 7 | `ticket-breakdown-docs` | [07-tickets](program-reward-poin/07-tickets) | `TICKETS_v0.1.md`, **`.xlsx`**, **`.csv`** | 1 Epic, 6 Stories, 24 Subtasks (PM, Design, BE, FE Web, FE App, QA); import-ready CSV |
| 8 | `uat-testcase-docs` | [08-uat](program-reward-poin/08-uat) | `UAT_v0.1.md`, **`.xlsx`** | 18 test cases (5 positive, 13 negative), flow analysis, 11-category Negative Matrix, behavior gaps |
| 9 | `jira-ticket-publisher` | [09-jira-publish](program-reward-poin/09-jira-publish) | `JIRA-DRY-RUN`, `JIRA-PUBLISH-REPORT`, `MANIFEST.json` | **SIMULATED**: dry run, publish report, and resume manifest formats |

In a real project the order is 1 → 7, then 9, then 8 (test cases are written during development).

## Following one ID end to end

One example to trace across documents: a redemption that fails because the reward is out of stock.

| Document | ID |
|---|---|
| URS | UR-003 Redeem points for a shopping voucher |
| PRD | PR-003 Redeem points · BR-005 Out of stock · Edge case #2 |
| Handover | DEMO-03 |
| Handback | ELM-03-04 "Tukar Sekarang" button · ST-03-03 out-of-stock state |
| Tracking plan | EV-06 `reward_redeem_failed` (`error_type = out_of_stock`) |
| Tickets | ST-04 AC4 · ST-04-BE / FEW / FEA / QA |
| Jira (simulated) | CONTOH-16 (Story ST-04) |
| UAT | TC-RWD-007 (Negative · STATE) |

## Running the prototype

Requires Node.js 22 or later.

```bash
cd examples/program-reward-poin/04-prototype/reward-poin-prototype
npm run dev      # open the address shown in the terminal
npm test         # starter's built-in tests
```

In the sidebar, choose the **Tukar Poin** (redeem points) or **Voucher Saya** (my vouchers) flow, then pick a scenario: success, insufficient points, out of stock, daily limit, network error, or no vouchers. The **Mode Spec** button shows SCR/PR/BR labels on every screen.

## Notes

- **Jira (step 9) is simulated.** This example is not connected to Jira. The site `example.atlassian.net`, project `CONTOH`, and keys `CONTOH-n` are fictional. In real use, issue keys come only from Jira's responses.
- The `.docx` and `.xlsx` files can be rebuilt from the `.md` files with each skill's `scripts/`, for example:

```bash
python3 skills/tracking-plan-docs/scripts/build_xlsx.py examples/program-reward-poin/06-tracking-plan/APP-2026-001-TRACKING-PLAN_v0.1.md
```
