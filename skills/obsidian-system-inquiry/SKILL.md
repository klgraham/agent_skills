---
name: obsidian-system-inquiry
description: Answer a systems question from Obsidian notes. Use to trace dependencies, explain behavior, weigh a decision, or predict what a change might affect. Return a small evidence map that can be browsed in K-Plex.
---

# Obsidian system inquiry

The user's question is the only required input. Accept it in the invocation or the current request. If no question is present, ask for it. Use any scope the user provides, such as a project or time period; otherwise infer a narrow scope and state assumptions that affect the answer.

## Find the evidence

- Start in the active or explicitly selected vault if authorized. Keep personal and work vaults separate. If more than one vault is plausible and the choice matters, ask which one rather than searching across them.
- Search the question's key terms and aliases in note titles, bodies, tags, and properties as available. Follow the relevant links. Read the actual passages before citing them. Check dates, versions, and whether apparently independent notes repeat the same source.
- If the vault is unavailable or the notes do not settle the question, say what you could inspect and what is missing. Use material the user supplied. Look beyond the vault only if authorized, and label outside evidence separately.

## Answer and map

Start with the best-supported answer, or say what cannot be determined. Include only the relationships that change the answer. For each, name the direction and meaning, cite a verified wikilink or note path and heading, and mark the relationship as documented, inferred, or unknown. A shared tag or sequence of events does not establish dependence or causation. A note that documents a claim does not by itself verify the claim.

Name the strongest relevant contradiction or plausible alternative, the assumption the answer hinges on, and one low-cost observation or test that would distinguish the explanations. For a change question, say what you expect to happen and under which conditions. Do not report proposed checks as completed.

## Optional K-Plex view

When the map is worth keeping, suggest directional links between existing notes using named Obsidian properties. Reuse the vault's conventions where you can verify them. Otherwise label new names such as `depends_on`, `supported_by`, and `contradicts` as proposals, not configured relationships. Use tags for topics. A K-Plex view is not an exhaustive vault search.

K-Plex is optional. Return the answer, source-linked map, and next check in chat. Do not modify notes or plugin settings unless the user asks.
