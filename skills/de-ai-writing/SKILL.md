---
name: de-ai-writing
description: >-
  Strip the structural fingerprints that make prose read as AI-generated, or write clean so they
  never appear. Grounded in StoryScope (Russell et al., 2026), which shows that AI writing is
  separable from human writing by discourse-level choices — over-explained themes, tidy single-track
  structure, performed sensory detail, vague references, low diversity — that survive a surface
  style edit. Use this skill whenever the user asks to "de-AI", "humanize", "make this sound less
  like AI / ChatGPT / a model", "remove the AI tells", or asks "does this read as AI?", AND as a
  self-applied check before handing the user any substantial piece of prose (essay, blog post,
  story, strategy memo, long-form reply). Covers both fiction and non-fiction; fiction-specific
  rules are gated so they only fire on fiction. Do NOT use for short transactional text, code,
  or data.
---

# De-AI Writing

## What this is actually fixing

Most "de-AI" advice targets surface tells: em-dashes, "delve", "tapestry", the rule-of-three,
"it's not just X — it's Y". Those matter, but they are **fleeting** — newer models drop them and a
light edit removes them (StoryScope notes fine-tuning cut detectability from 97% to 3%).

This skill targets the **durable** fingerprints: discourse-level choices that a style pass doesn't
touch. StoryScope isolated these in fiction by stripping all style features and still detecting AI
at 93% macro-F1. They are harder to fake because they're about *how the piece is built*, not how
it's worded.

Two jobs:
- **Edit mode** — take a draft and remove the fingerprints.
- **Write-clean mode** — avoid them while drafting in the first place (this is the better mode; run it as a final check before outputting prose for the user).

## The one rule that matters most

**Remove the tell. Do not cosplay a human.** These are statistical tendencies, not laws. The
failure mode of a naive de-AI pass is overcorrection: bolting flashbacks onto a linear essay,
forcing an ambiguous ending where a clear one belongs, sprinkling fourth-wall asides into a memo.
That reads *more* artificial, not less. The goal is to stop defaulting, not to perform idiosyncrasy.
When in doubt, cut — don't add ornament.

## Provenance — be honest about it

StoryScope is a **fiction** study. Each pattern below is tagged:
- `[paper]` — directly measured in the study.
- `[transfers]` — the mechanism generalizes cleanly to non-fiction.
- `[fiction-only]` — fire only when the piece is fiction.

When you apply a `[transfers]` rule to non-fiction, you're extrapolating past what was tested. That's
fine, but don't dress it up as a measured finding.

## The five fingerprints (summary)

Read `references/patterns.md` for the full playbook — stats, fiction vs. non-fiction guidance, and
before/after rewrites. Apply each as a diagnostic question, then a fix.

1. **Over-explanation / moralizing** `[paper][transfers]` — spelling out the meaning the reader
   could infer. AI narrators state the theme 77% of the time vs. 52% for humans. In non-fiction:
   the restated thesis, the "the takeaway is…", the closing paragraph that re-explains the body.
   *Fix:* delete the gloss. Trust the reader to land it.

2. **Structural streamlining** `[paper]` (fiction) / `[transfers]` (weakly) — tidy single track,
   few subplots, protagonist-driven resolution, clean closure. *Fix in fiction:* allow loose ends,
   subplots, non-protagonist causes. *In non-fiction:* this transfers weakly — argument *should* be
   linear. The real tell is the absence of any acknowledged tension or counter-current, not linearity
   itself. Don't manufacture mess.

3. **Performed sensation** `[paper]` (fiction) / `[transfers]` (as inflation) — emotion rendered
   through the body (81% vs. 38%): "her chest tightened" instead of "she was afraid". Setting as
   mood-mirror; lush sensory density. *Fix in fiction:* sometimes just name the feeling — humans do,
   3.5x more. *In non-fiction:* the analog is manufactured vividness and inflated texture; cut it,
   state plainly.

4. **Walled-off / vague reference** `[paper][transfers]` — vague allusion over specifics; avoids
   naming real works, places, brands; rarely addresses the reader. Humans name specifics ~2x as
   often. **This is the highest-value fix for non-fiction.** *Fix:* replace "studies show" with the
   study, "experts argue" with the person, "a major city" with the city.

5. **Default-reaching / low diversity** `[paper][transfers]` — narrow repertoire, morally tidy
   framing, the predictable example, the safe both-sides non-stance (humans write morally ambivalent
   protagonists 59% vs. 38%). *Fix:* take the actual position; pick the non-obvious example; let a
   genuine tension stay unresolved instead of resolving it neatly.

## Claude self-check `[paper]`

If you (the model) wrote the draft, you carry a specific fingerprint StoryScope identified for Claude:
flattest event escalation of any model, most uniform narrative voice, a reverent/continuist stance
(honoring conventions rather than challenging them), a taste for epilogues and quiet endings, and
near-total avoidance of dream sequences. Translated to any prose: watch for **flat dynamics and a
single even register start to finish**. Vary intensity. Let something land hard. Don't always exit quiet.

## Workflow

**Edit mode:**
1. Detect register first — fiction or non-fiction? This gates which rules fire.
2. Pass through the five fingerprints in order. For each, quote the offending span, name the
   fingerprint, propose the fix.
3. Apply fixes by **subtraction first** (cut the gloss, the inflation, the vague hedge), addition
   only where genuinely warranted (a specific name, a real reference).
4. Stop before overcorrecting. Re-read: does it now read as *trying* to seem human? Back off.
5. Hand back the revised text. If the user wants to see the reasoning, give a short change log
   keyed to the five fingerprints — not a line-by-line lecture.

**Write-clean mode:**
- Hold the five fingerprints as constraints while drafting, not as an after-pass.
- Before outputting any substantial prose, run the Claude self-check and fingerprints #1 and #4
  at minimum (over-explanation and vague reference) — these are where model prose leaks most.

## Scope guard

Don't trigger on short replies, code, lists, data, or tasks where the user wants information, not
crafted prose. The skill earns its cost on pieces long enough to *have* a discourse structure.
