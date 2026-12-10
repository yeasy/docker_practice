# mdPress for book publishing

`tools/mdpress.lock.json` is the single renderer lock for this repository.
Normal CI, PDF previews, release artifacts and Pages (if configured) all
use its version, source commit and platform archive SHA-256. They do not
follow the mdPress “latest release” alias.

To evaluate a renderer upgrade before changing the lock, manually run the
**CI** workflow with **latest_mdpress_canary** enabled. It produces only
diagnostic workflow artifacts, not public previews, release downloads or
a Pages deployment. It checks the downloaded archive against the
upstream checksum manifest, unlike a locked build, which requires the
committed hash and exact source commit.

To promote a candidate, verify its published tag, commit and archive
checksums, update the lock in a PR, and compare the books' titles,
chapter order and links, formulas, images and PDF pagination with the
current published baseline. Keep the old lock in Git for rollback.
A failing comparison should stop the version bump, not disable a check.
