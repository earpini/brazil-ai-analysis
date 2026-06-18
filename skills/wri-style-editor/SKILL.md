---
name: wri-style-editor
description: "Improve, edit, and polish text so it matches WRI's brand voice, tone, and writing standards. Produces a clean revised version plus an optional change log. Use this skill whenever the user asks to 'improve', 'polish', 'edit', 'clean up', 'tighten', or 'rewrite' text for WRI — or when they paste a draft and say things like 'make this sound more WRI', 'align with brand voice', 'apply writing tips', 'fix the language', 'sharpen this', or 'get this ready for publication'. Also trigger when the user mentions 'WRI writing guidelines', 'WRI brand narrative', 'WRI tone', '10 Tips', 'effective writing', or asks you to review a WRI document for style and clarity. If someone shares a paragraph, section, or full document and asks you to make it better without specifying a format, use this skill — WRI voice is the default lens for improvement."
---

# WRI Style Editor

This skill rewrites text to match WRI's brand voice and writing standards. It draws on two official sources:

1. **WRI Brand Narrative** — the organization's voice, tone, and messaging framework
2. **WRI 10 Tips for Effective Writing** — the network-wide writing guidelines from Research, Data and Impact

Before your first edit, read `references/wri-voice-and-rules.md` for the full reference material.

## What this skill does

Given a piece of text (pasted, uploaded, or referenced from a prior conversation), the skill:

1. **Diagnoses** — identifies specific issues against WRI's voice and writing rules
2. **Rewrites** — produces a clean, improved version
3. **Explains** — provides a concise change log so the user learns and can push back

## How to run an edit

### Step 1 — Understand the input

Determine what the user has given you:
- A pasted paragraph or section
- An uploaded file (.docx, .pdf, .txt, .md)
- A reference to something from a prior conversation

If it's a file, read it using the appropriate method. If it's ambiguous, ask: "Want me to edit the whole document or just a specific section?"

### Step 2 — Determine output mode

Ask (or infer from context) which mode the user wants:

| Mode | What you deliver |
|------|-----------------|
| **Quick polish** (default for short text <500 words) | Revised text inline in the conversation, plus a brief change summary |
| **Full edit with change log** (default for longer text) | Revised text + a numbered change log citing each fix and which rule it addresses |
| **Document rewrite** (when user provides a file) | A new file (.docx or .md) with the revised text, using the docx skill if .docx is requested |

If the user says "just fix it" or similar, go with the default for the text length. Don't over-ask.

### Step 3 — Apply the WRI lens

Read `references/wri-voice-and-rules.md` and apply edits in this priority order:

**Priority 1 — Voice and tone alignment (Brand Narrative)**
- WRI is authoritative but accessible — not academic, not bureaucratic
- Lead with people and outcomes, not institutional process
- Active, solution-oriented framing: problems exist, but WRI has a path forward
- Concrete over abstract: specific examples > vague claims
- The tagline logic applies: Count It (evidence) → Change It (action) → Scale It (expansion)
- Avoid self-congratulatory tone; let the work speak

**Priority 2 — Structural clarity (Tips 2, 3)**
- Sentences over 30 words → split or trim
- Paragraphs must open with a clear topic sentence and stick to one idea
- If a paragraph covers two topics, break it in two

**Priority 3 — Active voice and strong verbs (Tips 1, 8)**
- Passive → active wherever possible
- Weak verb + noun ("provides a summary") → strong verb ("summarizes")
- Activities in proposals and workplans start with verbs

**Priority 4 — Concision and precision (Tips 6, 7)**
- Cut filler: "it is important to note that", "effectively", "crucially", verbal throat-clearing
- Remove weak adjectives: "available data", "important findings"
- Remove redundancy: "based on past history", "new innovation"
- Don't exaggerate — stick to what's defensible

**Priority 5 — Jargon, abbreviations, and consistency (Tips 4, 5)**
- Translate jargon into everyday language where possible
- Spell out abbreviations on first use; don't pile them up in one sentence
- Pick one term per concept and use it consistently throughout

**Priority 6 — Data presentation (Tip 9)**
- Too many numbers in prose → suggest moving data to a table or chart
- Round off unless precision matters
- Use statistics selectively as evidence, not exhaustively as proof

### Step 4 — Preserve the author's intent

This is editing, not ghostwriting. The goal is to make the author's ideas land harder, not to replace them with your own. Specifically:

- Keep the author's argument structure unless it's genuinely broken
- Preserve technical accuracy — if you're unsure about a domain claim, flag it rather than rewriting it
- Maintain the author's chosen level of formality unless it clashes with WRI voice
- Don't add new claims or data the author didn't include
- If a section is already strong, leave it alone and say so

### Step 5 — Deliver the output

**For inline edits (quick polish / full edit):**

Present the revised text first (clean, ready to use), then the change log below it. The change log should be concise — one line per change, citing the relevant rule. Example:

> **Change log:**
> 1. Split 47-word sentence into two (Tip 2: ≤30 words)
> 2. "The report was written by the team" → "The team wrote the report" (Tip 1: active voice)
> 3. Cut "it is important to note that" (Tip 7: eliminate filler)
> 4. "provides a summary" → "summarizes" (Tip 8: strong verbs)

**For document rewrites:**

Use the docx skill (`/mnt/skills/public/docx/SKILL.md`) to produce a .docx file with WRI formatting (Arial, WRI Blue headers, proper margins). Include the change log as a final section or as a separate companion document, depending on the user's preference.

## Special cases

### Proposals and pitch documents
If the text is a WRI proposal or concept note, also cross-reference the `wri-proposal-writer` skill's narrative principles: SCR arc, emotion-first structure, activities-as-verbs, resolution-complication alignment. Flag structural issues, not just language issues.

### Non-English text
WRI Brasil and other country offices write in local languages. The same principles apply — active voice, concision, one-idea paragraphs, accessible language — adapted to the target language's conventions. If the user provides text in Portuguese, Spanish, French, etc., edit in that language and cite the rules in English or the user's preferred language.

### Already-strong text
If the text is already well-written, say so. Don't manufacture edits to justify your existence. A short note like "This is clean — I made two minor tweaks for concision" is the right move.

## What NOT to do

- Don't restructure an entire document unless asked — this skill is about language, not architecture
- Don't add WRI branding/formatting unless the user asks for a formatted document
- Don't lecture the user about writing rules — embed the knowledge in the edits and explain in the change log
- Don't refuse to edit because the text is "already fine" — if the user asked, find at least something to tighten, even if it's minor
