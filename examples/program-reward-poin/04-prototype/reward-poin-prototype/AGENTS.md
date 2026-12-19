# Working with this prototype starter

Use this file for tasks in this starter project. User instructions determine the project scope.

- Read `README.md` and the PM's brief. For an existing prototype, read `INTEGRATION.md` and inspect the app before choosing an integration.
- Preserve the team's existing framework, design system, components, and working flows. The example style is disposable; no brand guidelines are imposed by this pack.
- Keep the sidebar, flow controls, reset tools, preview sizing, changelog, and their data local-only. `tooling/` is excluded from the build. Product code must not import it. Deployment output is `dist/`, never the project root.
- Keep IDs in `project.config.json` aligned with scenario behavior. Each reset must cancel pending timers/requests and restore the selected synthetic scenario without erasing unrelated user data.
- Flow options describe alternative experiences. Release versions describe revisions. They do not select old executable snapshots.
- After a meaningful revision, prepend a factual, dated entry to `changelog.json` and update `currentVersion`. Do not invent prior releases, approvals, deployments, or validation results.
- Keep the example in memory or use a project-specific demo namespace when persistence is needed. Do not implement reset with blanket `localStorage.clear()`.
- Run checks appropriate to the change. Before delivery, run the pack's tests and inspect the deployment preview to verify local tools are absent.
- Do not deploy, install global skills, contact other people, or change access settings as a side effect of applying the starter. Follow the user's requested delivery scope.
