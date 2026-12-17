# Google sign-in for SBX

Add `--kit ./google-signin` from the repository root alongside a browser and an application kit. The planned registry name is `docker.io/olegselajev241/sbx-google-signin:0.2.0`.

The [descriptor](google-signin.yaml) grants HTTPS access to Google account endpoints seen in a Studio trial, including the Estonian endpoint, and two static asset hosts. The [instructions](context.md) leave authentication and consent to the person using the browser. The mixin supplies no browser, passwords, OAuth tokens or Gmail permissions. The resulting signed-in profile can still give applications and guest processes access to sensitive account data.

Keep application redirects with the application. For example, `accounts.youtube.com` belongs to Studio. For a service with optional Google login, select this mixin in the environment only when using Google. Require `google-signin` in the site descriptor only if every supported workflow needs it.

This host list is a starting point for other sites. Check sign-in in a fresh browser, review blocked destinations individually and confirm the return to the intended application. A provider declaration validates composition only. It cannot verify authentication, tenant policy or session isolation.
