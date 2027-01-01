# sys-exec-model

Use `/sys-exec-model` on its own when a technical recommendation leaves
you wondering what would actually go wrong. It uses the preceding
discussion. Quote a particular claim to focus on it, or name a mechanism
for a detailed walkthrough.

Copy this directory into your host's skills directory. See the
[skill instructions](SKILL.md).

## Example: unpack a recommendation

An assistant reviewing a queue suggests, "Wait for consumer completion
before recycling the buffer." You reply with just `/sys-exec-model`.

**The queue can be empty while the consumer still needs the buffer.**
Suppose the queue holds a pointer to buffer X and the producer reuses X
as soon as the queue empties. Here is one possible failure.

```text
Time    Producer                  Queue         Consumer
  1     Write message A to X      empty
  2     Enqueue address of X      &X
  3                               empty         Take &X
  4     Overwrite X with B        empty         Still holding &X
  5                                             Read B, expecting A
```

At step 3 the consumer has the address. It hasn't read the message yet.
Waiting for the consumer to signal its last read moves step 4 after step 5.
If the queue instead gives the consumer an independent copy of the bytes,
overwriting X cannot change that copy.

## Example: explore the mechanism

> /sys-exec-model How does the pointer handoff work? --html

The offline page can follow one message from publication to reuse. For
example, a snapshot just after step 3 explains why the queue can be empty
while the buffer is still in use.

```text
Producer pointer ----+
                     +--> [Buffer X holds A]      [Queue empty]
Consumer pointer ----+
```

Both pointers reach the same bytes. The queue entry is gone, but the
consumer still has its pointer. Whether the producer can reuse X depends
on how the two sides coordinate access.

## Formats

The default and `--md` produce a Markdown artifact. Use `--html` for a
standalone offline HTML artifact. Put the flag before or after the topic,
or use it alone with the skill to revisit the current discussion. The host
handles artifact sharing.
