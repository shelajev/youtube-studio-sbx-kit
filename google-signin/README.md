# Sign in with Google in a sandbox browser

When I sign in to YouTube Studio in Estonia, Google can send me to `accounts.google.ee`. Someone in the UK might get `accounts.google.co.uk`. This kit lets a browser reach those regional sign-in pages. You still choose your account, enter your password and approve the sign-in yourself.

Docker Sandboxes (SBX) runs a coding agent in a separate environment on your computer. A kit adds something to that environment, such as a browser or instructions for a particular site.

For this example, [install Docker Sandboxes](https://docs.docker.com/ai/sandboxes/) on a machine that supports its Display feature. The command below starts Codex, an AI agent you talk to in the terminal. You'll need access to Codex. Follow its sign-in prompt if this is your first run. SBX opens Chromium on your desktop. Codex connects to that same browser through a tool called Chrome DevTools MCP. You can sign in yourself and then ask Codex to work in the tab you just opened.

You'll need access to a YouTube channel for this example. Choose an account with only the permissions you need. The agent can act with those permissions and its model provider may receive page content.

SBX restricts which websites the sandbox can reach. The first kit supplies Chromium. The second adds Google sign-in pages to the list of allowed sites. The third adds YouTube Studio and gives Codex instructions for reviewing videos.

Run this in your terminal to create a sandbox named `studio-review`.

```sh
sbx run codex --name studio-review --display \
  --kit docker.io/olegselajev241/sbx-chromium-display:2.2.5 \
  --kit docker.io/olegselajev241/sbx-google-signin:0.2.2 \
  --kit docker.io/olegselajev241/sbx-youtube-studio:0.2.2
```

Open https://studio.youtube.com/ in the Chromium window and sign in. Select your channel and ask Codex in the terminal to list the last five published videos without changing anything. The Studio kit allows accounts.youtube.com for the redirect back to YouTube. If you build a kit for another site, include that site's redirects in its own kit.

The kit contains no passwords. Processes in the sandbox can access the signed-in session.

## Which domains does it allow?

Version 0.2.2 includes 187 exact Google Accounts hostnames on port 443. I used [Google's list of domains](https://www.google.com/supported_domains) and the [regional sign-in pattern Google documents](https://support.google.com/chrome/a/answer/6334001?hl=en). The kit also allows `www.gstatic.com` and `ssl.gstatic.com` for static resources. Every process in the sandbox gets the network access. The kit doesn't add a wildcard for Google services.

The list is fixed for this release. If a page still fails to load, open another terminal on your computer and run `sbx policy log studio-review --type network` to see which host was blocked. Keep the log private because it can reveal the sites you visit.

If you recognize a blocked hostname and have verified the site needs it, replace HOSTNAME in `sbx policy allow network --sandbox studio-review HOSTNAME:443`. This lets every process in that sandbox reach that host.

## Use Google sign-in without YouTube

Start a fresh sandbox with just the browser and Google sign-in kits. You can skip the YouTube channel requirement for this example.

```sh
sbx run codex --name google-login --display --kit docker.io/olegselajev241/sbx-chromium-display:2.2.5 --kit docker.io/olegselajev241/sbx-google-signin:0.2.2
```

In a second terminal, run `sbx policy allow network --sandbox google-login HOSTNAME:443` for the site you trust, replacing HOSTNAME with its exact domain. Repeat for any verified redirect host the site needs. Open the site in the sandbox browser and choose Google sign-in.
