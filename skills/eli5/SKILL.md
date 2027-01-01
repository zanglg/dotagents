---
name: eli5
description: "Use for /eli5 or requests for a beginner-friendly visual explanation. Accept --md or --html before or after the topic. Default to terminal-friendly Markdown."
---

Treat a standalone `--md` or `--html` at the start or end of the request
after `/eli5` as the output format. Exclude the flag from the topic.
Without a flag, honor a format requested in plain language or default to
Markdown. Use the topic from the request or conversation. Ask only if unclear.

Assume the reader is new to the topic. Lead with a picture, then explain it
in a few short sentences in the user's language. Use a familiar analogy or
example. Keep the explanation accurate as you simplify it.

## Markdown (default or --md)

Reply directly in chat. Create a file only if asked.

Draw the idea with ASCII arrows and simple shapes in a fenced text block.
Keep each line within 80 terminal columns. Stack steps vertically or split
wide diagrams into smaller ones. Use spaces for alignment. The result should
be readable over SSH without colors, special fonts or a Mermaid renderer.

## HTML (--html)

Create a self-contained HTML page that teaches the main idea through large
pictures. Show one step or relationship per picture, using inline SVG or CSS
and a short caption.
Keep labels readable on small screens and give each picture a text alternative.

Share the finished page as an artifact or a local HTML file. If the host
cannot deliver files, return the complete HTML in a single code block.
