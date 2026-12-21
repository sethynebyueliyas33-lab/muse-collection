---
name: release-notes
description: Draft release notes from merged changes since the last tag. Use when the user asks for a changelog or release summary.
---

# Release notes

1. Find the last tag: `git describe --tags --abbrev=0`.
2. List commits since that tag: `git log <tag>..HEAD --oneline`.
3. Group into Added, Changed, Fixed, Removed. Skip merge commits and chores.
4. Write one plain sentence per item, with the PR or issue number if present.
5. Write the draft to `RELEASE_NOTES.md`. Do not tag, push or publish.
6. Finish by listing any commit you could not classify.

<!-- UNVERIFIED: frontmatter fields follow the common SKILL.md convention.
     Run `muse skills validate .` before installing. -->
