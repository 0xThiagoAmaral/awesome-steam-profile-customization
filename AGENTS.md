# Repository instructions

This is a directory of resources for public Steam profile customization. Write public-facing content in English.

## Editorial style

Use [Humanizer](https://github.com/blader/humanizer/blob/a32f24407364c74c812b43c15926d638bee1e072/SKILL.md) (v4.0.0, MIT) as the editing reference for README entries, documentation, issue and PR drafts, and commit messages. Read the linked skill when available. Apply its reference-writing register: plain, neutral language suited to a technical directory.

- Start with the resource or change and say what it does. Cut filler, staged introductions, repetitive conclusions, promotional adjectives and unsupported claims.
- Use simple verbs and specific features. Avoid forced lists of three, unnecessary dashes and decorative bold text. Keep technical terms such as Steam Showcase, Workshop, GIF and SHA where they are accurate.
- Match the existing entry format: `- [Name](URL) - Description.` Use one concise description; keep material pricing, permission and compatibility caveats even if they need a second sentence.
- Preserve URLs, names, numbers, dates, evidence, uncertainty, code, commands and Markdown anchors. Do not invent features, tests, personal experience or security endorsements.
- Review the entire draft, revise it, then compare it against its sources. Keep prose that already reads naturally. Do not edit merely to produce activity.
- Disclose AI assistance in editorial PRs and issues where applicable. Humanizer is an editing aid, not a way to bypass authorship, review or external index requirements.

## Maintenance

Read [contributing.md](contributing.md) and [docs/maintenance.md](docs/maintenance.md) before proposing changes. Automated research should read the current catalog, avoid duplicate entries and issues, and submit meaningful changes for maintainer review. Do not merge editorial changes automatically.

Run `python3 scripts/check_catalog.py` before submitting catalog edits. Do not execute third-party tools or extensions to validate a listing. Do not change workflows, permissions, licenses or credentials as part of editorial work.
