# eli5

Copy this directory into your host's skills directory. The [skill](SKILL.md)
defaults to Markdown you can read directly in an SSH session.

Put `--md` or `--html` before or after the topic.

| Request | Result |
| --- | --- |
| `/eli5 how does DNS work?` | ASCII diagram and a short explanation in chat |
| `/eli5 how does DNS work --md` | Explicitly select the same Markdown format |
| `/eli5 how does DNS work --html` | Illustrated HTML page you can open offline |

The agent reads the flags as part of your prompt. No shell command or
terminal app is required. Ask for a file if you want to save the Markdown.

This is a portable implementation of Thariq Shihipar's
[eli5 plugin](https://github.com/anthropics/claude-plugins-community/tree/d384e89be45cda3353221d11b877b9b2c869d7b6/eli5).
It uses original instructions and reads the topic directly from the conversation.
