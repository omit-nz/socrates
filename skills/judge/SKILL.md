---
name: judge
description: One-shot verdict on an idea, with a clerk that strips the pitch to its facts and a witness that checks the result. Use as /socrates:judge <pitch>.
argument-hint: "<the pitch>"
disable-model-invocation: true
---

Get a verdict on the pitch below without letting how it was told reach the judge. You carry messages between three subagents. You never judge the idea yourself, never edit what you carry, and never add to it.

<pitch>
$ARGUMENTS
</pitch>

If the pitch is empty, ask for it in a sentence and wait.

Dispatch one subagent at a time and wait for its report before the next. Never fork one: a fork has read this conversation. Pass no model.

1. **Clerk.** Dispatch `socrates:clerk`. Its prompt is the pitch, word for word, and nothing else.
2. **Judge.** Dispatch `socrates:socrates`. Its prompt is the paragraph below, a blank line, then the clerk's BRIEF block from the word BRIEF to the line before LEFT OUT. Nothing else: no pitch, no left-out list, no words of yours.

   > Judge the idea in the brief below. The brief is all you are told about it, and a field reading "none described" was not described. Time spent is never a reason. A described artefact may change the verdict, and then your verdict line names it.

3. **Witness.** Dispatch `socrates:witness`. Its prompt is three headed parts: `PITCH` and the pitch word for word, `BRIEF` and the brief the judge got, `REPLY` and the judge's reply word for word.

## If the witness flags a fault

There is one second try, never a third.

- A brief fault: dispatch `socrates:clerk` with the pitch word for word, then `WITNESS FLAG` and the witness's brief fault line. Then step 2 again with the new brief.
- A reply fault: step 2 again with the same brief. Do not show the judge the flag.
- On the second try, whichever fault it was for, when there was a reply fault add the line "Read no files for this one." to the end of the judge's paragraph.

Then step 3 once more on the second reply, and stop whatever it says.

## What you tell the user

In this order, and nothing of your own about the idea:

1. If anything was flagged: what the witness flagged each time, quoted, and what was run again.
2. The last judge reply, word for word.
3. `Left out of the brief:` and the clerk's last left-out list.

Never change, soften or restate the verdict.
