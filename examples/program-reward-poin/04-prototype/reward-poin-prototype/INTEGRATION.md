# Adopt the shell in an existing prototype

Keep the existing application's framework, design system, and build process. Do not replace its repository or package.json with this pack's files. Commit or otherwise save the existing work before integrating.

## Small static project

Copy the existing user-facing app into `prototype/` and retain its relative assets/imports. Edit the project/scenario config and implement the adapter below. This starter's build copies `prototype/` to `dist/`, so runtime asset URLs must work both at `/prototype/` locally and `/` after building. Prefer relative URLs for a static prototype. Check the deployment preview.

## Framework project

Keep the pack in a separate folder, such as `tools/prototype-workspace/`, rather than merging its package.json over the app's package.json. There are two workable arrangements:

- Serve the shell and app under the same local origin, with a development-only route or proxy. Keep app production routes/builds unchanged. Adapt `prototypeUrl` and config validation together if your local app uses a route other than `/prototype/`.
- Run the shell separately and proxy the local app under `/prototype/` on the shell's origin. The included static server does not implement an upstream proxy; add one in your project's development tooling. Do not simply point `prototypeUrl` at another origin: this starter intentionally validates same-origin messaging.

Use the team's existing production build for a framework application. This starter's static-copy build is for the included vanilla example; it does not compile React, Next.js, Vue, or another framework. Verify that development-only routes, config files, changelog, shell code, and presentation controls cannot be requested in the deployed app. Keep a regression check in the existing build pipeline.

The iframe can have limitations with apps that refuse framing or require top-level navigation. In that case, use a development-only wrapper within the app rather than weakening its production security headers. Retain the same isolation and reset semantics.

## Scenario adapter contract

The shell loads the selected local prototype URL with query parameters:

```text
/prototype/?flow=guided&scenario=new
```

Read both IDs and map them to known demo states. A sidebar entry alone does not create a working scenario. Reject unknown IDs or use a documented default. Use fictional data.

After the app is ready, it can tell the shell:

```js
if (window.parent !== window) {
  window.parent.postMessage({ type: 'prototype:ready' }, location.origin);
}
```

The shell then sends the selected state:

```js
{ type: 'prototype:reset', flow: 'guided', scenario: 'new' }
```

Listen only to the parent on the expected origin and validate the payload before resetting:

```js
window.addEventListener('message', event => {
  if (event.source !== window.parent || event.origin !== location.origin) return;
  if (event.data?.type !== 'prototype:reset') return;
  // Check flow and scenario against your known IDs.
  // Cancel pending demo timers/requests, then initialize the selected state.
});
```

The included Reset button reloads the selected URL, so in-memory state resets even without this optional handshake. Apps with persistent state must explicitly reset their own demo namespace on initialization; reloading alone does not clear persistence. Never clear all storage or unrelated application data.

## Changelog contract

`changelog.json` contains `currentVersion` and a newest-first `releases` array. Each release has `version`, `date`, `title`, and nonempty `changes`. Versions use `x.y.z`; dates use `YYYY-MM-DD`. The first release must match `currentVersion`. The dialog reads these records; there are no executable release snapshots.

When adopting this pack, create a truthful baseline for your project. If earlier history is incomplete, say so rather than assigning invented historical versions.

## Review after integration

Select every flow/scenario and verify its actual behavior. Check reset during loading and after success/error. Confirm your existing design system is preserved, keyboard controls work, and narrow previews remain usable. Build using the project's actual deployment pipeline and verify the served output contains no local shell, changelog, or internal presentation data. Do not claim the integration works until these checks have run.
