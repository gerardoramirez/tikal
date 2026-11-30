# Project brief

Open this file when a product idea, pitch, or project prompt has to become a build. Leave it closed for ordinary edits in a repo whose scope is already written down.

The brief is the boundary. Code follows the first launch in that brief. `tikal.project.md` stays the repo overview: commands, layout, and architecture.

## Before code

Write the brief to `plans/<short-name>-brief.md` at the repository root. Keep it out of `ai-coding-tools/`.

If `docs/htdd/AGENTS.md` exists, the HTDD gate still governs implementation. The brief does not widen a milestone. If the first launch includes a surface the current milestone excludes, stop and say so.

Extract what the source already says. Ask only when a missing piece would change what you build. A clear first launch can proceed with empty market figures. Stop when the concept and the launch cannot be told apart.

## What to write

Use these headings. Under each one, write the source's facts. When the source has nothing for a heading, write "Nothing given." and move on.

### Concept

The long-term idea in a few sentences. Name each side that would take part, and what that side wants in exchange.

### First launch

The narrower product you will actually build. Name every side in this launch, what each one does, and how they meet. A worked example shows this launch. Record the example. Build the launch.

Say which steps people run by hand. Software in this launch is the part that has to exist for the launch to be true: the proof, the record, or the thing the next party sees.

### What the figures cover

Which research, market sizes, and revenue assumptions belong to the first launch. Keep a ceiling separate from the slice you are going after. A bottom-up case and a top-down case can both sit here. When the source gives a first year and later years, the first launch owns the first case. Say what one fee, placement, or project has to cover. Label each assumption, and keep the source's label when it calls a figure an estimate. These figures explain the launch. They become acceptance criteria only when the product must display them, or when the user asks to hit them.

### Not established

Routes the source names and does not set up: a legal structure, committed capital, who is responsible when something goes wrong, a kind of participant who is not allowed in yet. Quote the gap. Leave the gap empty of invention.

### Left out on purpose

Models the source refuses, including the usual version in this category. A certificate where the source wants proof. A simulated project where the source wants a real one. A payment scheme the source names and rejects. Write them down so a later session does not add them back.

### How the first launch works

The steps, in order. Who assembles the information, who sees it, what they send back, what the product does, and where the product steps back. Name the gate the launch already requires, such as a license, capital, or access. Name the admission filter when the source gives one.

Follow the wedge's order: the side you commit first, how many you need, and the question you ask them. Their answer sets what the launch has to prove, before any tool for the other sides.

Name the rules this launch has to enforce. A fee that still applies after the introduction. A sign-off before anything touches a live system. Limits on access.

### What the launch has to prove

The artifact a later party has to trust. If the source says an older signal failed, name that signal and the artifact that replaces it. Say what the artifact contains and who stands behind it. A quote needs its reason. A finished project needs what was broken, what shipped, who uses it, what changed, and who signed. If the launch has nothing to prove beyond the result, write "A result is enough."

### Why this launch is possible now

Causes the product can use: supply, demand, a rule, or a cost that changed. A cause that does not change the first build stays in the brief.

### What pays, and when

Who pays, who is not charged, and why. What is earned at launch, what repeats, and what is later. Later years and later lines stay in this section.

### Who else is in the market

Each player has one role: rival, invited participant, partner, source, or later competitor. The role decides whether you build against them, invite them, draw from them, or leave them out. A source supplies people or businesses you need. Leave that source's product unbuilt.

For the closest model, write what it has already proved and the single difference this launch bets on.

### Wedge

One place to start, the gate you must hold, which side you sign first, how many of them you need before the others, and the wider motion this launch leaves out.

### Risks that change the build

Each risk names the design consequence: vetting, verification, what you show the customer, what you do when supply leaves. If the launch touches someone else's live systems or data, the consequence includes the gate before that happens. A name another party already uses stays unsettled until the source clears it. A risk with no consequence is not a feature.

### Boundary

One short close. Prove the first launch. Assess the wider concept after that. Repeat any route that is still unestablished, and anything left out on purpose.

## Build from the brief

- Implement the first launch.
- Build that launch's nouns. The wider concept stays in the brief so a later session can find it. A second category, a second region, or a second kind of participant waits until this boundary says to assess it.
- People keep the steps the brief marks as hand work. Build the proof, the record, and the thing the next party sees.
- Leave every later line, every unestablished route, and every model left out on purpose out of the design, the schema, and the copy.
- Sign the side the wedge names first. Their answer sets what the launch has to prove.
- Store and show whatever "What the launch has to prove" requires.
- Treat an invited participant as supply or demand. Building a rival product for them is a different launch. A source stays a source.
- A news figure, a competitor's revenue, or a growth rate stays in the brief unless the first launch displays it.
- The next implementation plan names this brief and stays inside the boundary.
