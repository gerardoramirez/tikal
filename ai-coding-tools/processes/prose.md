# Prose

Open this file when writing user-facing prose: docs, release notes, in-app copy, posts. Leave it closed for code, comments, commit messages, reviews, and the process files themselves.

This file is how that prose should sound. Who the reader is, and whether the product belongs in the piece, live in that project's `tikal.project.md`.

## Write

- Use contractions in ordinary sentences. Keep the full form for real emphasis or for legal text.
- Mix long sentences with an occasional short one. A run of clipped sentences, stacked fragments, or a one-word sentence is a miss.
- State the point. A contrast is for a real difference. Skip the family that sets up one claim so another can replace it: "It's not X. It's Y.", "X, not Y.", "not only X but Y", "less about X and more about Y".
- Use plain words. Skip delve, leverage, utilize, robust, seamless, elevate, unlock, empower, tapestry, testament, nestled, bustling, myriad, plethora, foster, and garner. Write "use" for utilize, "strong" for robust, and "smooth" for seamless.
- Name the action. "Create clarity", "reduce friction", "build momentum", and "drive alignment" hide what happens.
- Start on the concrete point. Skip "In today's...", "Let's dive in", "Here's the thing", "The truth is", and "At its core".
- End on the last concrete point. Skip "In conclusion", "Ultimately", and "At the end of the day".
- If the reader already sees the implication, stop.
- Assess the work plainly. Skip praise of how sharp, deep, or ready it is.
- Use two items or four when that is the real count. A triad in every list is a rhythm. Count the real items.
- Write to the actual reader. Skip "Whether you're X or Y" and "From startups to enterprises".
- If a paragraph could move to another industry with a noun swap, it is too generic.
- An example has to show something specific. Use one ordinary name when a name is required. Don't assemble a demographic cast.
- Use bold for a term that needs emphasis. Don't use an em dash. A colon introduces a list, not a pause.
- Commit to the claim, or hedge it once. Skip "it's worth noting", "X is crucial", and a stack of may, might, and could.

## Check

Run this on the draft:

```bash
python3 ai-coding-tools/scripts/check_prose.py draft.md
```

It prints `path:line: rule: snippet` for each mechanical tell: the em dash, the banned words, the canned openers and closers, the contrast templates, and the phrases "worth naming", "reality check", "to be honest", and "load-bearing". It doesn't judge rhythm, specificity, or whether a contrast is real. Fix the hits, then read the draft aloud for the rest. Run it on the draft you are publishing. It doesn't edit the file, and nothing registers it as a hook.
