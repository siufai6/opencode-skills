---
name: conversation-branching
description: Save and restore conversation checkpoints to enable branching discussions within a session. Use when the user says "save this as", "checkpoint", "save point", "branch off", "go back to [saved point]", "restore", or wants to return to a previous conversation state after exploring a tangent.
---

# Conversation Branching

Enable saving conversation state as named checkpoints and restoring them later.

## Workflow

### Saving a Checkpoint

When the user asks to save the current conversation state:

1. Run the save script with a name:
```bash
python3 scripts/save_point.py <name>
```

2. The script extracts the current conversation context (key decisions, open questions, current state) and writes it to `~/.config/opencode/conversation-points/<name>.md`

3. Confirm to the user the checkpoint was saved and what was captured.

### Listing Checkpoints

When the user asks what checkpoints exist:

```bash
python3 scripts/list_points.py
```

### Restoring a Checkpoint

When the user says "go back to <name>" or "restore <name>":

1. Read the checkpoint file: `~/.config/opencode/conversation-points/<name>.md`
2. Acknowledge restoration and summarize the saved state
3. Continue the conversation from that point

### Deleting a Checkpoint

When the user asks to remove a checkpoint:

```bash
rm ~/.config/opencode/conversation-points/<name>.md
```

## Checkpoint Format

Each checkpoint file contains:

```markdown
# Checkpoint: <name>
- **Created**: <timestamp>
- **Summary**: <brief description of current state>
- **Key decisions**: <bullet list>
- **Open questions**: <bullet list>
- **Files/paths referenced**: <relevant paths>
- **Next step**: <what was about to happen>
```

## Important Notes

- Checkpoint names should be short and memorable (e.g., "auth-flow", "before-refactor", "main")
- The user can save multiple checkpoints and branch freely between them
- Each restore does NOT delete the checkpoint — they can be restored multiple times
- If the user wants to continue from a checkpoint without losing the current branch, save the current state first
