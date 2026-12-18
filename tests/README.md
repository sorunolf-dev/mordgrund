# Quality checks

Run locally with Node 22:

```sh
node tests/check-release.mjs
node --test tests/duel-v2.test.mjs
```

The GitHub workflow runs these checks automatically. Passing checks establish syntax validity and simulated adapter behavior only. They do not establish Firebase rule enforcement, browser compatibility, puzzle solvability or Android behavior.

Before enabling duels_v2, test the candidate rules in an isolated Firebase emulator, including concurrent claims, duplicate UID across roles, stale disconnects and member-only reads. Never deploy candidate rules to production merely because the Node checks pass.
