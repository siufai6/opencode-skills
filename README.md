# conversation-branching
## What problem does it solve?
During a conversation sometimes you want to explore a tangent or dive deeper into a side topic, you lose the ability to easily return to where you were. Scrolling back and asking "what were we doing?" is clunky and wastes context.
conversation-branching lets you:
- Save named checkpoints of the current conversation state (key decisions, open questions, next steps)
- Branch off freely to explore tangents, debug issues, or ask deep-dive questions
- Restore any checkpoint instantly to jump back to a previous point without losing context
Think of it like git branch / git checkout for conversations.

## How to use it:
- Save a point: Say something like "save as main: we're discussing the auth flow" and I'll store the state
- List points: Ask "what checkpoints do I have?" and I'll show all saved ones
- Restore: Say "go back to main" and I'll read that checkpoint and resume from there
- Branch: After saving, ask any tangent question, then return with "restore main"
The skill will trigger automatically when you use phrases like "save as", "checkpoint", "go back to", or "restore".
