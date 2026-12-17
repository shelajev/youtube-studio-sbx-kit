# YouTube Studio for Docker Sandboxes

Give an agent a dedicated Chromium profile for one channel. Sign in yourself in the SBX Display window. Ask for a weekly view breakdown or compare your most watched videos. This community example uses the web session you open in the sandbox. It needs no personal browser profile or YouTube API key.

## Run from this checkout

Use a local [Docker Sandboxes installation with v3 kits](https://docs.docker.com/ai/sandboxes/customize/) and a backend that supports `--display`. The example uses Antigravity and mounts no workspace. Run from the repository root.

```sh
sbx env run
```

Review the plan. [sbxenv.yaml](sbxenv.yaml) selects Antigravity, Chromium and the local Studio kit, and enables Display. The guest entrypoint registers the Chrome DevTools MCP server if missing and opens Studio on first launch. Antigravity needs its own model access. Sign in to Studio yourself, complete MFA and choose the channel before giving the agent a task. Run the same command to return to the agent.

**Optional clipboard access.** These settings apply across local SBX sandboxes and persist. Check the existing values and enable only the direction you need. The environment file leaves them alone.

```sh
sbx settings get clipboard.textPaste
sbx settings get clipboard.textCopy
sbx settings set clipboard.textPaste true  # host to display via paste gesture
sbx settings set clipboard.textCopy true   # sandbox to host
```

Restore previous overrides afterwards or use `sbx settings unset KEY` for a setting that previously used the default.

Try this with an account you have permission to use.

> In YouTube Studio, report the top five published videos by views in the last 90 days. Include the exact dates, views, watch hours and CTR. Mark missing values. Use only Studio, return the answer here and leave the channel unchanged.

Check the date range and one row against Studio. If the site prompts for authentication, take over yourself. The [agent instructions](youtube-studio/context.md) describe the task. They are guidance, not a read-only access control.

## Why two kits?

The [Chromium kit](https://github.com/shelajev/chromium-display-sbx-kit) provides `chromium` and `chrome-devtools-mcp`. The [Studio descriptor](youtube-studio/youtube-studio.yaml) requires both capabilities and supplies network grants and agent context. SBX checks the selected set at creation. It does not retrieve a provider for you. Another provider must also support the commands used in this walkthrough.

These are declarations in kit metadata. SBX does not scan the guest's PATH. A different kit can provide both names, or two kits can provide one each. The example entrypoint specifically expects `sbx-chrome` and `/opt/sbx-chromium/bin/sbx-browser-mcp`. Adapt it when swapping providers.

After the first Docker Hub release, replace `./youtube-studio` in the environment file with `docker.io/olegselajev241/sbx-youtube-studio:0.2.0`. Keep the Chromium provider. To compose the mixin manually with another agent, for example Codex, use a separate sandbox.

```sh
sbx run codex --name studio-codex --display \
  --kit docker.io/olegselajev241/sbx-chromium-display:2.0.3 \
  --kit ./youtube-studio
```

## Switch visibility

Keep the Wayland window minimized to retain the running process. To try headless mode, first finish any edits and pause agent work. Each command below **restarts Chromium**. The profile persists but tabs, unsaved work and authentication may be lost.

```sh
sbx exec studio-demo env SBX_CHROME_HEADLESS=1 sbx-chrome restart https://studio.youtube.com/
sbx exec studio-demo sbx-chrome diag
# To show the window again
sbx exec studio-demo env SBX_CHROME_HEADLESS=0 sbx-chrome restart https://studio.youtube.com/
```

## Access and troubleshooting

- Use a low-privilege channel account. Processes running as the same guest user can access session data. The agent can act with the account's permissions and its model provider may receive content. Keep sensitive data out of prompts and logs.
- The allowlist reflects a Studio analytics trial. It includes an Estonian Google sign-in endpoint. Other regions may prompt for additional domains. Inspect requests locally and approve only destinations needed for your task. Rotating video playback servers, uploads, support and ad networks are outside this example.
- The workload, other kits and inherited SBX rules can permit additional hosts. Check the effective policy before relying on isolation. Keep raw logs private.
- To pause the sandbox, run `sbx stop studio-demo`. To discard the demo and its local profile, sign out, then run `sbx env rm` from the repository root.

```sh
sbx policy log studio-demo --type network
sbx policy check network --sandbox studio-demo studio.youtube.com:443
sbx policy check network --sandbox studio-demo mail.google.com:443
```

## Build and release

SBX builds the source kit during creation. For a separate local build, use Docker Buildx in a build environment with access to the v3 frontend. The descriptor is the build file. The context contains only the descriptor and agent instructions.

```sh
docker buildx build --load --tag local/sbx-youtube-studio:0.2.0 \
  --file youtube-studio/youtube-studio.yaml youtube-studio
```

[GitHub Actions](.github/workflows/kit.yml) checks Linux amd64 and arm64 on pull requests and pushes to main. Those builds do not publish. Before releasing, test the checkout with a fresh sandbox as above.

1. Prepare `olegselajev241/sbx-youtube-studio` on Docker Hub with the intended visibility. Set Actions secrets `DOCKERHUB_USERNAME` and `DOCKERHUB_TOKEN` in GitHub. The username can also be a repository variable. Use a token with push access to the target repository.
2. Update the descriptor version and examples together. Merge to main and wait for the build to pass.
3. Tag that commit with the matching stable version. For the initial release run `git tag v0.2.0` and `git push origin v0.2.0`. This publishes both `0.2.0` and `latest`. Only release newer versions because each release moves `latest`.
4. Check the two platforms in the workflow output, then repeat the quickstart with the published reference and a fresh sandbox name.

Apache-2.0. This independent example is unaffiliated with YouTube.
