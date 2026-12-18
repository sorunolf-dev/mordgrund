# Online security – release gate

## Current limitation
The existing UID-keyed players collection permits additional authenticated users to join a known room. The candidate rules validate individual records but do not enforce a two-player limit. Realtime Database rules do not provide a general child-count operation; do not deploy an assumed numChildren() rule.

## Proposed migration
Use a separate versioned room namespace with exactly two permitted slot keys (h and g). Each slot contains an owner UID and presence. Claim an empty slot using a transaction; rules must enforce owner identity, immutable ownership until deletion, role matching the slot, and deny all other slot keys. Require an existing host before guest admission. Use member-only reads for presence; expose only minimal admission information separately if needed. Do not grant broad parent writes. Validate reconnect and onDisconnect behavior before deployment. Keep legacy Alpha namespace unchanged. A server-authoritative admission service is preferable if stronger invitation authorization or rate limiting is needed.

## Required emulator tests (not yet executed)
- Unauthenticated reads and writes denied.
- Host can claim empty host slot; guest can claim empty guest slot only after host exists.
- Concurrent claims of same slot: exactly one succeeds.
- Third slot and owner replacement denied.
- Nonmember cannot read player presence or modify either slot.
- Member cannot modify opponent slot or change own role.
- Own slot removal and reconnect work; stale disconnect cannot remove another owner's slot.
- Invalid names, scores, unknown fields and malformed payloads rejected.
- Legacy Alpha still uses its existing namespace and rules.
- Identity deletion removes active presence before deleting authentication account.

## Release blockers
Implement versioned client and rules together, execute emulator tests and two-device tests, define orphan retention and cleanup, then obtain explicit deployment approval. Client-submitted scores are not authoritative even if arithmetic is valid.
