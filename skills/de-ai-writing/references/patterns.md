# Fingerprint playbook

Full breakdown of the five fingerprints from StoryScope (Russell, Rajendhran, Pham, Iyyer, Wieting,
2026, *StoryScope: Investigating idiosyncrasies in AI fiction*). Stats below are the study's
human-vs-AI gaps, averaged across Claude, GPT, Gemini, DeepSeek, and Kimi. Each section gives the
diagnostic, the fix, and a before/after.

Tags: `[paper]` measured directly · `[transfers]` mechanism generalizes to non-fiction ·
`[fiction-only]` fire only on fiction.

---

## 1. Over-explanation / moralizing `[paper][transfers]`

**What the study found.** AI narrators explicitly state the story's theme 77% of the time vs. 52%
for humans. AI dialogue serves philosophical debate more (59% vs. 34%). AI scores ~20% higher on a
1–5 thematic-explicitness scale and shows tighter "thematic unity" — every element marched toward
one stated point. The paper's phrase for it: **over-determination**. AI spells out meaning rather
than trusting the reader to infer it.

**Diagnostic question.** Is the piece telling the reader what to conclude, where the material
already implies it?

**Fix.** Delete the gloss. The grieving-character arc that ends with the narrator naming the lesson;
the essay paragraph that restates the thesis you just demonstrated; the "what this shows is…"
sentence. Cut it and check whether anything is actually lost. Usually the inference was already
available and stating it was the tell.

**Fiction before:** *He set down the photograph. He understood now that grief was not something you
moved past but something you carried, and that carrying it was its own kind of love.*
**After:** *He set down the photograph and did not pick it back up.*

**Non-fiction before:** *The data is clear. What this ultimately teaches us is that incentives, not
intentions, drive behavior — a lesson policymakers ignore at their peril.*
**After:** *The data is clear: incentives moved behavior; intentions didn't.*

---

## 2. Structural streamlining `[paper]` fiction · `[transfers]` weakly

**What the study found.** AI favors tidy single-track narratives: 79% have no subplots (vs. 57%),
resolutions are protagonist-driven 69% of the time (vs. 46%), and endings resolve through internal
understanding/acceptance 47% of the time (vs. 27%). Causal chains are tighter and more continuous.
Humans are messier — more subplots, ambiguous endings, external/accidental causes, nonlinear time
(see #6 below, which the paper treats as a human-elevated feature set).

**Diagnostic question (fiction).** Does everything resolve cleanly, on schedule, through the
protagonist's own choice, with no loose threads?

**Fix (fiction).** Permit a subplot that doesn't tie off. Let an outcome turn on chance or another
character. Leave a question open. Consider nonlinear ordering if the material supports it — but only
if it serves the piece (see the overcorrection warning).

**Non-fiction caveat.** This transfers *weakly*. Exposition and argument are *supposed* to be more
linear than fiction; manufacturing structural mess makes non-fiction worse. The genuine tell in
non-fiction is not linearity — it's the **absence of any acknowledged counter-current**: no tension,
no objection taken seriously, every point confirming the thesis. Fix that by engaging a real
counterargument, not by scrambling the structure.

**Overcorrection warning.** Do not add flashbacks, ambiguity, or loose ends mechanically. A forced
nonlinear opening on a piece that wants to be linear is a *new* tell.

---

## 3. Performed sensation `[paper]` fiction · `[transfers]` as inflation

**What the study found.** AI conveys emotion through the body 81% of the time vs. 38% for humans
("a tightening chest, cold sweat, dimming lamplight" instead of "afraid"). AI uses more smell
imagery (82% vs. 57%), leans harder on setting as a mirror of inner state, and runs denser sensory
description. Humans use explicit emotion labels 29% of the time vs. just 8% for AI.

**Diagnostic question (fiction).** Is every feeling dramatized through body and weather, never just
named?

**Fix (fiction).** Name the feeling sometimes. The relentless somatic-metaphor default is itself the
fingerprint; plain statement ("she was afraid") is, counterintuitively, the more human move because
humans alternate. Thin out the sensory density. Stop using the room to telegraph the mood.

**Non-fiction analog.** Bodily-emotion rendering rarely appears, but its cousin does: **manufactured
vividness** — ornamental sensory framing, scene-setting that performs significance, texture added to
make plain claims feel weighty. Cut it. State the point.

**Non-fiction before:** *Walking into the quarterly review, you could feel the tension hanging thick
in the air, the fluorescent lights humming over rows of anxious faces.*
**After:** *The quarterly review was tense.*

---

## 4. Walled-off / vague reference `[paper][transfers]` — highest value for non-fiction

**What the study found.** Humans reference specific texts and authors at nearly double the AI rate
(47% vs. 24%) and balance explicit with implicit reference more evenly. AI sticks to vague allusion
(72% vs. 50% "implicit echoes") and avoids naming real brands, places, and works. Humans break the
fourth wall far more (67% vs. 39%) and address the reader directly more (28% vs. 7%). The paper's
image: AI "writes as though no one is watching."

**Diagnostic question.** Where the text gestures at evidence, authority, or a referent, is it named
and specific — or hedged and generic?

**Fix.** Replace the placeholder with the particular:
- "studies show" → the study, the year, the finding
- "experts argue" → the named person
- "many companies" → the company
- "a large city in the region" → the city
- "as the saying goes" → who said it

This is the single highest-leverage move for making non-fiction read as human-authored, and it
*improves the writing on the merits* — specificity is better prose regardless of detection. If you
don't have the specific, that's a research gap to fill or flag, not a hedge to paper over.

**Fiction note.** The fourth-wall and reader-address findings are real but `[fiction-only]` for
application — don't bolt "dear reader" asides onto a memo. The transferable half is naming concrete,
real-world referents.

**Before:** *Recent research suggests that remote work has reshaped how teams collaborate, and many
leading firms have adapted accordingly.*
**After:** *Microsoft's 2023 Work Trend Index found remote teams held more meetings but shorter ones;
GitLab rebuilt its entire handbook around async-first defaults in response.*

---

## 5. Default-reaching / low diversity `[paper][transfers]`

**What the study found.** Human stories draw from a broader repertoire: more locations, more dialogue
relative to narration, more subplots integrated into theme (42% vs. 21%), and **morally ambivalent
protagonists far more often (59% vs. 38%)**. AI converges on a narrow set of defaults — the five
models cluster tightly together in narrative space, well separated from the dispersed human region.
Human stories are measurably *rarer* (mean rarity percentile 0.71 vs. 0.49).

**Diagnostic question.** Is this the first, safest, most expected version — the default example, the
tidy moral frame, the both-sides non-stance?

**Fix.**
- Pick the non-obvious example over the canonical one.
- Where the framing wants a clean good/bad split, find the genuine ambivalence and keep it.
- In opinion non-fiction: take the actual position instead of surveying all sides and landing
  nowhere. A real stance is rarer than a balanced summary.
- Let a real tension stay unresolved rather than resolving it neatly for closure's sake.

**Before:** *There are valid arguments on both sides of the remote-work debate, and the right answer
likely depends on each organization's unique circumstances.*
**After:** *Remote work trades a measurable productivity bump for an unmeasurable erosion of the weak
ties that make a culture. Most firms are pricing the first and ignoring the second.*

---

## 6. (Human-elevated) Temporal complexity `[paper][fiction-only]`

Listed separately because it's the inverse of #2 and is **fiction-only** for application. Humans use
more time jumps, flashbacks, flash-forwards, and nonlinear framing to stage revelations (e.g., a
mystery that opens at the funeral and spirals backward). AI tells the same story front to back.

**Apply with care.** Only introduce nonlinearity in fiction, and only where it serves the piece. This
is the pattern most likely to be overcorrected into a new tell. Do not touch non-fiction chronology
for de-AI reasons.

---

## Claude's own fingerprint `[paper]`

StoryScope ran a 6-way attribution task and found per-model signatures. Claude was the *most distinct*
of the five AI models, defined by **restraint**:
- Flattest event escalation of any source — intensity barely rises.
- Most uniform narrative voice.
- Reverent/continuist toward tradition (extends conventions, rarely subverts them) — 62% of Claude
  stories vs. 39–56% for other models.
- Favors epilogues; prefers quiet endings over "avalanche" endings.
- Avoids dream sequences almost entirely.

**If you wrote the draft,** the transferable risk is **flat dynamics**: an even, controlled register
that never spikes, a careful even-handedness, a soft landing. Counter it by varying intensity,
letting one beat hit hard, and not always exiting on a quiet, tidy note. (For other models the
fingerprints differ — GPT over-indexes on gossip/rumor and distant retrospect; Gemini defaults to
external description and bleak settings; this section is the Claude-specific one.)

---

## Order of operations

1. Register check: fiction or non-fiction. Gate the `[fiction-only]` rules accordingly.
2. Subtract before you add: #1 (cut gloss), #3 (cut inflation), #5 (cut the safe default).
3. Add specificity: #4 (name the referent).
4. Structure, carefully: #2 / #6 only where the piece genuinely supports it.
5. Self-check for flat dynamics if you wrote it.
6. Re-read for overcorrection. If it now reads as performing humanity, you went too far.
