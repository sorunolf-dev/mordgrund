# Quality checks

Run locally with Node 22:

```sh
node tests/check-release.mjs
node --test tests/duel-v2.test.mjs
```

The GitHub workflow runs these checks automatically. Passing checks establish syntax validity and simulated adapter behavior only. They do not establish Firebase rule enforcement, browser compatibility, puzzle solvability or Android behavior.

Before enabling duels_v2, test the candidate rules in an isolated Firebase emulator, including concurrent claims, duplicate UID across roles, stale disconnects and member-only reads. Never deploy candidate rules to production merely because the Node checks pass.

## Private test server

Run `PORT=8765 node isolated/server.mjs` behind a private access gateway.
The server binds all interfaces. It serves only selected game assets and uses
in-memory duel slots with per-tab session tokens. It does not need Firebase.
A host leaving closes the room. Keep both tabs open during network interruptions.
Reloading loses the token. Disconnected slots expire after two minutes.
Scores are checked for consistency, but the client still knows the puzzle solution.
Use this server for testing only.

With Playwright 1.58.2 and Chrome installed, run

```sh
node tests/preview-access.mjs
node tests/browser-preview.mjs
node tests/mobile-duel.mjs
```

Set `CHROME` to a Chromium executable or `TEST_URL` to another local test
server URL ending in a slash. The downloadable workflow artifact is static
and excludes network duels.
