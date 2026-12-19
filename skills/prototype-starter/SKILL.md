---
name: prototype-starter
description: Create consistent PM prototypes across projects using the bundled presentation shell with a local flow/scenario sidebar, reset, preview sizes, and read-only changelog. Use for new project prototypes or requests to adopt this standard in existing prototypes; preserve the team's design system. Do not use for unrelated UI edits or production version switching.
---

# Consistent prototypes across projects

This skill carries the runnable starter in `assets/starter/`. Resolve paths from this skill's own directory. Do not require a starter ZIP or template already present in the user's new workspace. Read the bundled `assets/starter/README.md` for the starter's setup and contracts.

## New project

Infer the objective, intended users, journey, and scenario coverage from the brief. Ask only for information that blocks meaningful implementation. Keep user-selected frameworks and design systems; use the neutral example only when none is supplied.

For a new static prototype, run:

```sh
node <skill-directory>/scripts/create-project.mjs --dest <new-project-directory>
```

Choose the destination within the user's requested workspace. The script refuses nonempty directories and copies the bundled source into a new or empty directory. Do not overwrite existing project work to make the command succeed. The scaffold is a starting point, not task completion: implement the brief, copy, interactions, and scenarios afterward.

For a new project that requires a particular framework, preserve that choice and adapt the shell using `assets/starter/INTEGRATION.md`. Do not claim the static-copy build compiles framework code.

## Existing prototype

Inspect the project's instructions, framework, build scripts, UI, and design system. Read `assets/starter/INTEGRATION.md`. Add the presentation shell as development-only tooling; preserve working app code and package scripts. Use the bundled source directly instead of requiring the PM to locate a separate pack. Avoid duplicate or same-name installed skills.

## Shared presentation standard

- Keep a left sidebar with named flow alternatives, scenario descriptions, selected states, and a reset control. Keep the live prototype in the main preview area with useful preview widths.
- Keep the current project version at the sidebar bottom. Clicking it opens dated, expandable changelog notes. Previous revisions are informational only and never activate old code.
- Keep `project.config.json` and `changelog.json` as project-owned sources of truth. Match every flow/scenario ID to an implemented starting state. Name flows by behavior rather than confusing flow options with release versions.
- Make resets predictable with synthetic data; cancel pending work and reset only the demo's own state. Cover success, loading, error, and recovery when relevant to the brief.
- Keep presentation controls, config, and changelog outside deployment output, including Cloudflare. Use physical build exclusion rather than CSS hiding or client-side hostname flags. Product code must not import presentation tools. The bundled static build publishes only `prototype/` to `dist/`; verify the equivalent boundary in other frameworks.
- Let each project use its own design system, font, colors, content, and business rules. Standardize the presentation shell's layout and behavior; do not impose a brand system on the prototype.

## Updates and delivery

For subsequent work, keep the working shell and adapt project behavior rather than recopying the starter. Add accurate release notes and update the current version after meaningful changes. Create a truthful first project release when starting from the example; do not carry the template's example history into the real project's history. The skill package version and project release version are separate.

Run appropriate checks, exercise the requested flows and reset, and inspect deployment output for excluded local tools. For the bundled static project, run `npm test`, `npm run build`, and `npm run preview` as relevant. Explain how to run the result and what remains simulated. Do not deploy, alter access settings, or install global configuration as a side effect of creating a prototype.
