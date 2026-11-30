# Project brief

A product idea can describe a long-term concept and a first launch in the same prompt. Research and revenue often belong only to that launch. Some ways of taking part are named and left unestablished. An agent that treats every sentence as a requirement will build the whole concept, fill in the missing route, and store a price or a recommendation as a bare result when the point was the reason behind it.

The project-brief process is optional. Ordinary coding turns leave it closed. Open it when a pitch, a concept, or a project prompt has to become a build.

```mermaid
flowchart TD
  idea[Idea or pasted brief]
  extract[Extract the first launch]
  file["plans/name-brief.md"]
  build[Build that launch]
  idea --> extract --> file --> build
```

The diagram hides the hold. Market figures, later years, and any route the source leaves unestablished stay in the brief, along with any model the source refuses. The build uses the first launch's nouns. It keeps the proof a later party has to trust, and it leaves the steps people run by hand as the operation. The side the brief says to sign first sets that proof before the other sides get a tool.

The process id is `project-brief`. The skill `tikal-project-brief` names that id. `link_skills.py` ships the skill. `init_project.py` does not link it.

The filled brief belongs in `plans/` at the product repository root. Commands and architecture stay in that repo's `tikal.project.md`.
