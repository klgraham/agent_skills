---
name: obsidian-memory
description: Use the Obsidian folder configured by OBSIDIAN_KB_DIR as memory across sessions. Recall prior decisions when resuming work, save reusable project knowledge, and correct outdated notes.
---

# Obsidian memory

Read `OBSIDIAN_KB_DIR` from the agent's environment. It names the user's memory folder inside an Obsidian vault. Scope memory searches, link traversal, and edits to that directory. Resolve paths before writing, including symlink targets. If the variable is empty or the directory is inaccessible, report that and ask for the configured folder when the task needs memory.

## Installed Obsidian skills

| Skill | When to use it |
|---|---|
| `obsidian-markdown` | Write memory notes with properties, tags, and wikilinks. |
| `obsidian-bases` | Build a `.base` view to filter memories by topic or sort them by date. |
| `json-canvas` | Map relationships between notes on an Obsidian canvas. |
| `obsidian-cli` | Query or edit notes through the running Obsidian app. |
| `obsidian-headless` | Sync or publish a vault from the command line when requested. |
| `defuddle` | Extract readable Markdown from a web page used as evidence. |
| `knap` | Render a Markdown template from JSON or CSV records. |

Ordinary file reads and edits work directly inside the KB. For CLI operations, select the vault containing the KB and pass the note's vault-relative path.

## Recall

When a task depends on prior work, search before making a decision the user may already have made. Start with distinctive names, aliases, or phrases from the request. For example, to recover a decision about a CSV importer, search both note names and contents from the configured folder:

```sh
(
  cd -- "${OBSIDIAN_KB_DIR:?Set OBSIDIAN_KB_DIR to the memory folder}" || exit 1
  rg --files -g '*.md' | rg -i 'csv|import'
  rg -in -g '*.md' 'CSV importer|duplicate rows' .
)
```

Use topic tags to find related notes when the wording differs. Read the current answer and its evidence before using a match from the history section. Older notes may have neither headings nor tags, so include full-text search. If a note describes something that may have changed, verify it against the current source before relying on it. When answering a recall question, identify the supporting note by its path relative to the KB. If the search turns up nothing, say what you searched and leave the answer open.

## Memory note format

Use a descriptive filename and the following Markdown structure for each memory note. This example shows `Ledger CSV import.md` after a decision changed:

```markdown
---
tags:
  - ledger/csv-import
updated: 2026-12-01
---

# Ledger CSV import

## Current answer

When a ledger CSV lacks transaction IDs, keep duplicate rows. Two payments can have identical fields. For files with transaction IDs, use the ID to identify repeated payments.

## Evidence

- On 2026-12-01 the user clarified that the duplicate-row exception applies only to files without transaction IDs.

## History

- 2026-11-20 — The original import rule kept duplicate rows in all ledger CSVs. This explains duplicates in earlier imports.
```

- **Tags.** Every memory note must have a YAML `tags` list with at least one tag naming its project, subject, or workflow. Reuse a relevant KB tag when one exists. Write tags without spaces or a leading `#`. A generic `memory` tag alone is insufficient.
- **Updated.** Use `YYYY-MM-DD` for the day the answer or its evidence last changed. Leave it alone on recall and formatting-only edits. When adapting an older note with no known update date, use `updated: null` until a substantive edit supplies one.
- **Current answer.** State what a future reader should know or do, where it applies, and why. Lead with any condition that changes the answer.
- **Evidence.** Identify the source a reader can check, such as a document and section, a test and result, or a dated user decision. Mark an inference as such. If an older claim has no known source, say so.
- **History.** Include this section when an earlier answer explains past work. Date entries when known and keep superseded guidance here. Omit the section for a new note with no prior decision.

## Remember and revise

Save information that will change a future answer or action. Good candidates include a decision and its rationale, a stated preference with its scope, or a repeatable fix with the evidence that verified it. Omit credentials and incidental session chatter.

1. Search for the subject first. Read the existing note before editing it. If it already captures the same information, reuse it.
2. If the subject is new, use a descriptive Markdown filename and follow the folder's existing conventions. An empty KB can start with one note directly in the configured directory.
3. Apply the note format when creating or revising a memory. For older notes, merge the properties into the existing frontmatter and preserve user tags, links, and unrelated text. Link related KB notes when the connection helps retrieval.
4. When a decision changes, revise the current answer and cite the new evidence. If sources conflict and you cannot establish which applies, record the uncertainty in the current answer.
5. Reopen the saved note. Check that its tags describe the topic and a future search finds the current answer.
