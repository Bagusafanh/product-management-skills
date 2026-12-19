# Prototype Starter Pack

A neutral presentation shell for PMs: flow options on the left, an interactive prototype on the right, and a clickable current version at the bottom. Version history is informational; it never restores old code.

Use your own design system, framework, and project requirements. This pack has no brand assets, prescribed fonts, business rules, or external dependencies. The example uses system fonts and simple styling that you can replace.

## Start here

1. Extract the entire ZIP into a new project folder.
2. Open that folder in your AI coding editor.
3. Fill in the short brief in `START-PROMPT.md`, then paste it into your AI chat. Include this folder as context.
4. Ask the AI to read `AGENTS.md` and `README.md` before editing.

To try the included working example, install Node.js 22 or newer, open a terminal in the extracted folder, and run:

```sh
npm run dev
```

Open **http://127.0.0.1:4180**. No `npm install`, account, credentials, or API key is needed. Stop the server with Ctrl+C. If the port is in use, set the `PORT` environment variable to a different port before running the command.

Choose **Guided flow** or **Direct flow**, then a scenario. Reset returns to the selected scenario's starting state. The example includes a new visitor, returning visitor, loading, success, and error/recovery. The loading preset stays loading for demonstration; submitting the example form advances through loading to success.

## Skill or module? Both, for different jobs

| Part | What it does |
| --- | --- |
| `tooling/` | The actual working sidebar, flow/scenario controls, preview sizing, and changelog dialog. |
| `project.config.json` | Each project's title, description, flow IDs, scenario IDs, and local prototype path. |
| `changelog.json` | Project release history and the current version. |
| `prototype/` | The user-facing prototype. Replace the example with your project. |
| `AGENTS.md` | Project-level working rules, including local-only controls and design-system preservation. |
| `START-PROMPT.md` | A PM brief to give an AI, with no skill installation required. |
| `INTEGRATION.md` | How to add these tools to an existing prototype or framework project. |

This project was generated from the self-contained global `prototype-starter` skill. The skill carries the starter source; the generated project is independent and remains usable without an installed skill.

## Customize a new project

1. Change `title` and `description` in `project.config.json`.
2. Name flows by behavior, such as **Phone first** and **Claim first**, rather than naming them V1/V2. Flow alternatives and release revisions are different concepts.
3. Add scenarios with unique IDs within each flow. Implement matching IDs in your prototype's scenario adapter; adding a JSON entry does not implement a new product flow automatically.
4. Replace `prototype/` with your experience. Keep the existing design system if the team has one. Do not copy sample styling into an existing product automatically.
5. Update `changelog.json` after a meaningful group of changes. Keep newest first, match `currentVersion` to the first entry, and use a real date in `YYYY-MM-DD` format.

The current example is starter release **1.0.0**. When starting a real project, replace its example changelog with your project's real first release. Do not present the starter's release history as your project's history. Keep this pack's version separate from your project version.

Suggested project convention: `1.0.0` for the first review, `1.1.0` for a feature/flow revision, `1.1.1` for a small copy or behavior fix. Record what changed for reviewers rather than listing every code edit. Keep the existing convention when adopting the pack in another project.

## Build and deployment

```sh
npm test
npm run build
npm run preview
```

Open **http://127.0.0.1:4181** to inspect the deployment output. It shows the prototype alone. Deploy **only `dist/`** as a static site, including when using Cloudflare. Set the deployment build command to `npm run build` and output directory to `dist` in your chosen hosting workflow. This pack does not configure credentials, hosting, authentication, domains, or deployment permissions.

The build copies **only `prototype/`** into `dist/`. It does not copy `tooling/`, `project.config.json`, `changelog.json`, the skill, or project instructions. Never upload the repository root, run the local presentation server as the hosted app, or import `tooling/` into product code. Local presentation controls must remain absent from deployment output.

Do not put credentials, private documents, local-only notes, or presentation tools inside `prototype/`: everything in that directory is intended to be published. The built example is a static demo, not a backend application. It stores no form data and sends no real request. Hosting access control is a separate setup when your prototype is private.

## Working agreement for teams

- One scenario ID should always produce the same starting state. Use synthetic sample data and make reset deterministic.
- Keep project-specific flows in the project and generic presentation controls in the shell.
- Keep a single changelog as the source of truth. Viewing an old release must not change state or navigate to old code.
- Before a review, test the happy path, recovery, narrow layout, reset, and current-version label.
- Before sharing a hosted preview, inspect `npm run preview` and confirm no local controls or internal notes are present.
- Start each new project from a fresh copy of this pack. For an existing project, follow `INTEGRATION.md` and preserve the team's tooling.

Run `npm test` to check config and the local/deployment separation in this generated project.
