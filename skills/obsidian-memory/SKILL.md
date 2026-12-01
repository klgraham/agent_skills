---
name: obsidian-memory
description: Use the Obsidian folder configured by OBSIDIAN_KB_DIR as memory across sessions. Recall prior decisions when resuming work, save reusable project knowledge, and correct outdated notes.
---

# Obsidian memory

Read `OBSIDIAN_KB_DIR` from the agent's environment. It names the user's memory folder inside an Obsidian vault. Scope memory searches, link traversal, and edits to that directory. Resolve paths before writing, including symlink targets. If the variable is empty or the directory is inaccessible, report that and ask for the configured folder when the task needs memory.

Assume the [official Obsidian skills](https://github.com/obsidianmd/obsidian-skills) are installed. Use `obsidian-markdown` for note syntax and `obsidian-cli` when an operation needs the running app. For CLI operations, select the vault containing the KB and pass the note's vault-relative path. Ordinary file reads and edits work directly inside the KB.

## Recall

When a task depends on prior work, search before making a decision the user may already have made. Start with distinctive names, aliases, or phrases from the request. For example, to recover a decision about a CSV importer, search both note names and contents from the configured folder:

```sh
(
  cd -- "${OBSIDIAN_KB_DIR:?Set OBSIDIAN_KB_DIR to the memory folder}" || exit 1
  rg --files -g '*.md' | rg -i 'csv|import'
  rg -in -g '*.md' 'CSV importer|duplicate rows' .
)
```

Read matching notes in context, including their source and any later correction. If a note describes something that may have changed, verify it against the current source before relying on it. When answering a recall question, identify the supporting note by its path relative to the KB. If the search turns up nothing, say what you searched and leave the answer open.

## Remember and revise

Save information that will change a future answer or action. Good candidates include a decision and its rationale, a stated preference with its scope, or a repeatable fix with the evidence that verified it. Omit credentials and incidental session chatter.

1. Search for the subject first. Read the existing note before editing it. If it already captures the same information, reuse it.
2. If the subject is new, use a descriptive Markdown filename and follow the folder's existing conventions. An empty KB can start with one note directly in the configured directory.
3. Write the smallest entry that answers the likely future question. Include the project or situation it applies to, the source, and the date when timing matters. Attribute an inference explicitly. Link related KB notes when the connection helps retrieval.
4. When a decision changes, update the passage a future reader will find first. Keep the prior decision and its date as history if they explain earlier work. If sources conflict and you cannot establish which applies, record the uncertainty. Preserve unrelated text and user edits.
5. Reopen the saved note and check that a future search finds the current answer.

For example, if the user says “For the ledger importer, keep duplicate CSV rows because two payments can look identical,” a note titled `Ledger CSV import.md` could read:

> Keep duplicate rows in ledger CSV imports. Two separate payments can have identical fields. The user confirmed this when deciding how to handle repeated rows.

If the user later limits this rule to files without transaction IDs, revise that same note so the next importer task finds the narrower rule.
