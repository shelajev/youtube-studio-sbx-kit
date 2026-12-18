# Google sign-in for Docker Sandboxes

If your site uses Google sign-in, add this kit to the sandbox that runs your browser. You still enter your own password and complete MFA. The kit adds Google account destinations to the network policy and gives the agent instructions to wait for you.

Here's how I'd use it with YouTube Studio. You need Docker Sandboxes with Display support and a configured Codex agent.

```sh
sbx run codex --name studio-review --display \
  --kit docker.io/olegselajev241/sbx-chromium-display:2.1.1 \
  --kit docker.io/olegselajev241/sbx-google-signin:0.2.1 \
  --kit docker.io/olegselajev241/sbx-youtube-studio:0.2.1
```

Open https://studio.youtube.com/ in the Chromium window and sign in. Select your channel and ask Codex to list the last five published videos without changing anything. The Studio kit allows accounts.youtube.com for the redirect back to YouTube. Keep that host out of other applications unless they also need it.

The Google kit contains no credentials. Processes in the sandbox can access the signed-in session. Choose an account with only the permissions the task needs.

## Which domains does it allow?

In Estonia I saw `accounts.google.ee`. In the UK you might get `accounts.google.co.uk`. You shouldn't have to interrupt sign-in to configure that difference.

Version 0.2.1 includes 187 exact Google Accounts hostnames on port 443. I used [Google's list of domains](https://www.google.com/supported_domains) and the [regional sign-in pattern Google documents](https://support.google.com/chrome/a/answer/6334001?hl=en). The kit also allows `www.gstatic.com` and `ssl.gstatic.com` for static resources. Every process in the sandbox gets the network access. The kit doesn't add a wildcard for Google services.

The list is fixed for this release. If a page still fails to load, run `sbx policy log studio-review --type network` to see which host was blocked. Keep the log private because it can reveal the sites you visit.
