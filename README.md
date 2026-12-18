# Find your five most watched videos with the YouTube Studio kit

This kit lets a coding agent reach YouTube Studio and gives it instructions for reviewing videos. Try asking which five videos got the most views in the last 90 days. You sign in to a separate browser, so you can leave your everyday browser profile out of the task.

Docker Sandboxes (SBX) runs a coding agent in a separate environment on your computer. A kit adds something to that environment, such as a browser or instructions for a particular site.

For this example, [install Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) on a machine that supports its Display feature. The command below starts Codex, an AI agent you talk to in the terminal. You'll need access to Codex. Follow its sign-in prompt if this is your first run. SBX opens Chromium on your desktop. Codex connects to that same browser through a tool called Chrome DevTools MCP. You can sign in yourself and then ask Codex to work in the tab you just opened.

You'll need access to a YouTube channel for this example. Choose an account with only the permissions you need. The agent can act with those permissions and its model provider may receive page content.

SBX restricts which websites the sandbox can reach. The first kit supplies Chromium. The second adds Google sign-in pages to the list of allowed sites. The third adds YouTube Studio and gives Codex instructions for reviewing videos.

Run this in your terminal to create a sandbox named `studio-review`.

```sh
sbx run codex --name studio-review --display \
  --kit docker.io/olegselajev241/sbx-chromium-display:2.1.1 \
  --kit docker.io/olegselajev241/sbx-google-signin:0.2.1 \
  --kit docker.io/olegselajev241/sbx-youtube-studio:0.2.1
```

Open https://studio.youtube.com/ in Chromium, complete sign-in and any verification yourself and select your channel. In the terminal, ask Codex this question.

> Which five published videos got the most views in the last 90 days? Give me the exact dates, views, watch hours and click-through rate. Flag missing values. Use only Studio and leave the channel unchanged.

Check the date range and one row against Studio.

Asking Codex for a report does not enforce read-only access.

## Which sites can the sandbox reach?

Google sign-in can send you to a regional host. I saw `accounts.google.ee` in Estonia. The Google sign-in kit includes 187 exact Google Accounts hostnames on port 443, so you don't have to guess which one the sign-in flow will use. Every process in the sandbox can reach those hosts. It doesn't grant access to every service on google.com.

The Studio kit separately allows YouTube pages, account redirects, images and fonts. You can review analytics even if video playback is blocked. The kit leaves out the rotating hosts that serve video streams.

## Run the same kits with Antigravity

If you have this checkout and model access for Antigravity, run `sbx env run` from the repository root. Review the plan before accepting it. [sbxenv.yaml](sbxenv.yaml) pulls all three kits from Docker Hub and mounts no workspace. It registers the Chrome DevTools MCP server if needed and opens Studio on first launch. Use the same command to return to the sandbox.

The regular window is the default for Studio because sign-in can open popups. On macOS, if you want to close the window while the agent keeps working, try the [experimental detachable display](https://hub.docker.com/r/olegselajev241/sbx-chromium-display) in a separate sandbox. The bridge currently handles one window.

## Compose the browser, identity provider and application

| Mixin | Purpose |
|---|---|
| [Chromium](https://github.com/shelajev/chromium-display-sbx-kit) | Provides `chromium` and `chrome-devtools-mcp`. |
| [Google sign-in](google-signin/README.md) | Provides `google-signin` through Google account destinations and instructions for manual authentication. |
| [YouTube Studio](youtube-studio/youtube-studio.yaml) | Requires all three capabilities and adds YouTube account, dashboard and channel resources plus analytics guidance. |

SBX checks the selected set at creation. It does not retrieve a provider for you.

These are declarations in kit metadata. SBX does not scan the guest's PATH. A different kit can provide both names, or two kits can provide one each. The example entrypoint specifically expects `sbx-chrome` and `/opt/sbx-chromium/bin/sbx-browser-mcp`. Adapt it when swapping providers.

## Access and troubleshooting

- Use a low-privilege channel account. Processes running as the same guest user can access session data. The agent can act with the account's permissions and its model provider may receive content. Keep sensitive data out of prompts and logs.
- The Google list is pinned in [account-hosts.txt](google-signin/account-hosts.txt). Rotating video playback servers, uploads, support and ad networks are outside this example.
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
for kit in google-signin youtube-studio; do
  docker buildx build --load --tag "local/sbx-$kit:0.2.1" \
    --file "$kit/$kit.yaml" "$kit"
done
```

[GitHub Actions](.github/workflows/kit.yml) checks Linux amd64 and arm64 on pull requests and pushes to main. Those builds do not publish. Before releasing, test the checkout with a fresh sandbox as above.

1. Prepare `olegselajev241/sbx-google-signin` and `olegselajev241/sbx-youtube-studio` on Docker Hub with the intended visibility. Set repository variable `DOCKERHUB_USERNAME` and Actions secret `DOCKERHUB_TOKEN`. Use a token with push access to both repositories.
2. Update both descriptor versions, the version in the Google provider declaration and examples together. Merge to main and wait for the build to pass.
3. Tag that commit with the matching stable version. Only release newer versions because each release moves `latest`.
4. Check the two platforms in the workflow output, then repeat the quickstart with the published reference and a fresh sandbox name.

Apache-2.0. This independent example is unaffiliated with YouTube.
