# cursor-skillz

Custom command skills I wrote for use in Cursor (now Grok Build). Each skill is a markdown file you drop into your Cursor commands folder; invoking it runs a structured workflow instead of a one-off prompt.

## The skills

### brain-dump-to-plan
Converts an unstructured brain dump about a product or feature into a buildable plan in Plan Mode. Inspired by the Spec Kit Cursor commands. Use it when you know what you want but the requirements are still a pile of notes: it asks the clarifying questions, then produces an ordered plan you can execute step by step.

### SOLIDify
A refactoring agent that investigates code for SOLID principle violations and fixes them. It explains each refactoring in terms of the principle it demonstrates, creates new modules in new files, and keeps comments to docstrings. Examples are in Java; the principles apply to any object-oriented language.

### design-system-extractor
Generates a `DESIGN-SYSTEM.md` document inspired by an existing website and an optional text prompt. Inspired by the [Awesome Design](https://github.com/VoltAgent/awesome-design-md/tree/main/design-md) GitHub repository. Pass a URL plus any stylistic tweaks—colors, typography, spacing, or theme—to synthesize a customized design system spec.

### vibe-security
Audits a codebase for security vulnerabilities commonly introduced by AI coding assistants and explains how to fix them. Inspired by [Chris Raroque's Vibe Security Skill for Claude Code](https://github.com/raroque/vibe-security-skill/tree/main/vibe-security). Use it to surface real, exploitable issues prioritized by impact—skipping irrelevant sections and flagging critical findings first.

### githubeautify
Audits the GitHub repository connected to the current directory and lists the action items the owner should take to make it stand out to users, contributors, and recruiters. Based on the dev.to article [Making Your GitHub Repository Stand Out With 12 Easy Steps!](https://dev.to/kosa12/making-your-github-repository-stand-out-5gef). Checks the README, social preview banner, About section, folder structure and issue labels, contributing guide, GitHub Actions, Shields.io badges, license, project board, and GitHub Pages. It never edits files itself—any suggested new files (such as a README or LICENSE) are included in the output. Requires the [GitHub CLI](https://cli.github.com/).

## Usage

Copy the files from `skills/` into your project's `.cursor/commands/` folder, then invoke them by name in Cursor chat.

## License

MIT
