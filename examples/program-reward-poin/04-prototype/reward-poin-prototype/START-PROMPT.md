# PM project brief

Fill in the fields below, then paste the prompt into your AI coding editor with the whole starter folder available. Attach or reference your own screenshots, documents, and existing design system as needed. No skill installation is required.

```text
Help me build or update an interactive prototype using this Prototype Starter Pack.

Read README.md and AGENTS.md first. If this is an existing application, read
INTEGRATION.md and inspect its framework, design system, and working flows.

Project name:
[Name]

Objective and intended users:
[What we need to demonstrate and to whom]

New project or existing prototype:
[New / existing; point to the existing code if applicable]

Main journey:
[The user's steps from start to outcome]

Alternative flows to compare:
[Human-readable names and how each differs; or one flow only]

Scenarios to demonstrate:
[New user, returning user, loading, success, error, recovery; edit as needed]

Design system / visual references:
[Use our existing system at ... / use neutral example styling for now]

Content and business rules:
[Copy, validation rules, calculations, limits, and other known requirements]

Out of scope:
[Real APIs, real payments, authentication, or other excluded work]

Expected review outcome:
[What people should be able to click through and evaluate]

Implement the requested experience. Preserve existing working code and styling.
Keep the local left sidebar, flow/scenario controls, deterministic reset,
preview sizing, and informational changelog separate from deployable product code.
Use project.config.json and changelog.json as the shared sources of truth.
Connect every scenario option to an implemented starting state.
Do not invent requirements that affect the core journey; ask if truly blocked.
Run relevant checks and confirm deployment output excludes local controls.
Finish with how to run it, what works, and any remaining limitations.
Do not deploy unless I explicitly request deployment.
```

For a later revision:

```text
Update the existing prototype with the following changes: [describe changes].
Follow AGENTS.md. Preserve the existing design system and unaffected flows.
Update scenario behavior and project.config.json where needed. Add a factual
release entry to changelog.json, update currentVersion, and verify reset.
Confirm the build still excludes the local sidebar and changelog. Do not deploy.
```
