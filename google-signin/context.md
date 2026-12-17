# Interactive Google sign-in

Pause for the user to select an account, sign in, complete MFA and review consent. During authentication do not observe or interact with the page, capture screenshots, read clipboard contents or request credentials. Resume only after the user confirms the intended account and application are ready.

Work only in the requested application. Do not inspect profiles, cookies, tokens or browser storage, visit other Google services, approve new hosts, grant scopes or link accounts. If access fails, report the destination hostname and port only. Leave regional exceptions to the user. If sign-in expires, pause again.
