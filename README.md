# cursor-skillz

Custom command skills I wrote for use in Cursor (now Grok Build). Each skill is a markdown file you drop into your Cursor commands folder; invoking it runs a structured workflow instead of a one-off prompt.

## The skills

### brain-dump-to-plan
Converts an unstructured brain dump about a product or feature into a buildable plan in Plan Mode. Inspired by the Spec Kit Cursor commands. Use it when you know what you want but the requirements are still a pile of notes: it asks the clarifying questions, then produces an ordered plan you can execute step by step.

### SOLIDify
A refactoring agent that investigates code for SOLID principle violations and fixes them. It explains each refactoring in terms of the principle it demonstrates, creates new modules in new files, and keeps comments to docstrings. Examples are in Java; the principles apply to any object-oriented language.

## Usage

Copy the files from `skills/` into your project's `.cursor/commands/` folder, then invoke them by name in Cursor chat.

## License

MIT
