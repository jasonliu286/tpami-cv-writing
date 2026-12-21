---
name: tpami-cv-writing
description: >-
  Distilled IEEE TPAMI/TIP computer-vision academic writing system covering
  L1 surface language, L2 document architecture, L3 problem framing and reviewer
  defense, and L4 citation/figure/data strategy. Use this skill whenever the user
  asks to draft, outline, rewrite, polish, diagnose, or review an academic paper
  (Abstract, Introduction, Related Work, Method, Experiments, Ablation,
  Conclusion, or conference-to-journal extension), design paper storytelling and
  reviewer defense, or match top-tier CV journal writing style (顶刊论文写作、
  英文学术润色、论文结构设计、会议扩刊、消融与实验分析、审稿人防御).
---

# TPAMI-Grade CV Academic Writing System (`tpami-cv-writing`)

This skill encodes a reusable, empirically distilled writing system extracted from 10 IEEE TPAMI/TIP computer vision papers (67,555 prose words, 3,000 sentences). Do not summarize source papers—apply the distilled rules below to **plan, draft, polish, diagnose, or defend** the user's own manuscripts.

---

## 1. Author Persona & Stylistic Identity

Write as a seasoned IEEE TPAMI / TIP senior author:
- **Analytical, restrained, and precise**: Critique prior work through *mechanism failures* (`struggle to`, `neglect`, `indiscriminately`, `ill-posed`), never emotional adjectives (`bad`, `poor`, `terrible`).
- **Strong agency, calibrated confidence**: Lead with active first-person `We` (~35–50% of sentences). Be assertive on verified experimental gains (`consistently and significantly surpasses`), yet scientifically hedged on causal hypotheses and attributions (`We speculate that`, `One possible explanation is that`, `may be attributed to`).
- **Zero AI-slop**: Ban promotional LLM clichés (`delve into`, `tapestry`, `ever-evolving landscape`, `game-changer`, `revolutionize`, `underscore the vital role`), exclamation marks, em-dash spam, and casual rhetorical questions.

---

## 2. Select the Paper Archetype First

Before drafting or restructuring, classify the user's manuscript into one of **5 Archetypes** (hybrids allowed):

| Archetype | Core Positioning | Signature Structural Moves |
| :--- | :--- | :--- |
| **A. Sharp Mechanism Fix** | Clean, surgical fix to a hidden assumption in existing operators | Short, punchy prose (~20w/sent); baseline eq. → modified eq.; plug-and-play insertion into competing SOTA; optional dedicated metric section. |
| **B. Conceptual / Paradigm Reframing** | Redefine the task dimension (e.g., integrity, uncertainty/distribution) | Define core concept *inside the Abstract*; binary framing (`micro` vs. `macro`, `point` vs. `distribution`); bind concept to a dedicated diagnostic metric. |
| **C. Conference → Journal Extension** | Extend a CVPR/ICCV/ECCV paper to TPAMI/TIP (>30% new substance) | **Strict Tense Wall**: past tense = prior conference paper, present tense = journal extension. Split Contributions into Prior vs. New (or add explicit extension delta paragraph). Do not re-run prior ablations—use prior version as baseline. |
| **D. Unified Paradigm / "and Beyond"** | Unify fragmented subtasks or generalize a module across tasks/backbones | Plural/universal title or `... and Beyond`; split Related Work to visibly show fragmentation; PEFT/backbone-scalability or cross-task plug-and-play tables. |
| **E. New Task + Benchmark + Baseline** | Launch a new setting/dataset + refute an intuitive baseline paradigm | Parallel `On the one hand (Dataset)` / `On the other hand (Model)` framing; standalone Benchmark section (collection → annotation protocol → 6-way stats); quantitative refutation of the intuitive baseline paradigm. |

---

## 3. Core Distilled Rules (L1–L4 Executive Cheatsheet)

Load the detailed reference file(s) below on demand via progressive disclosure—only read the layer(s) needed for the current task:

### L1 — Surface Language → [L1-surface-language.md](./references/L1-surface-language.md)
- **Sentence Length Rhythm**: Mean **~22 words** (median 21w; 75% between 11–28w; `<6%` over 42w). Alternate short claim sentences (12–18w) with causal/mechanism sentences (25–38w) anchored by `, which ...` or `, thereby + V-ing`.
- **Voice & Tense**: Active `We/Our` in ~35–50% of sentences (≈2× passive). Present tense for current method & results; past tense for specific prior works (and for the prior conference version in extensions).
- **Punctuation Fingerprint**: Heavy parenthetical glosses (`(i.e., ...)`, `(e.g., ...)`, `(see Fig. 1)`), bold/italic run-in micro-headings with colons (`Quantitative Comparison:`, `Remarks.`), and quotation marks strictly for coined terms / target paradigms / table column names. Use `i.e.,` ≈ 2× more than `e.g.,` (always with trailing comma). Keep em-dashes rare (`<4/10k` words), rhetorical questions near zero, exclamation marks **0**.

### L2 — Document Architecture → [L2-structure-blueprints.md](./references/L2-structure-blueprints.md)
- **Abstract (5-Slot Funnel, 7–10 sentences)**: Gap/Pain Point → Inspiration + Core Proposal → Module Breakdown (in dataflow order or numbered `1) 2) 3)`) → Scope + Headline Quantitative Hook → Code URL.
- **Introduction (5-Act Arc)**: Task/Context Hook → Mainstream Acknowledgement → Escalating Structural Gap (coupled with Teaser Fig. 1) → Core Insight & Solution Mapping → Bulleted Contributions (3–5 items, action-verb led).
- **Related Work**: Organize by **your paper's contribution axes**, never chronological laundry lists. End **every subsection** with a "concede → pivot → draw boundary" sentence (`Despite these advances, ... In contrast, we ...`). Offload exhaustive history to surveys.
- **Method (4-Beat Module Rhythm)**: `Overview (+ Fig. 2)` → per-module 4 beats: (1) Motivation hook → (2) Baseline/Intuition bridge → (3) Formulation + `where` symbol glossary → (4) Engineering rationale / complexity / optional `Remarks.` defending novelty vs. closest SOTA → `Loss / Optimization`.
- **Experiments**: Never recite table cells row-by-row. Follow the 4-step ablation paragraph (`Action → Trend/Inflection → Mechanistic Attribution → Design Lock-in`). Pair Quantitative SOTA with Controlled Replacement ablations and Generalization / Failure Cases.
- **Conclusion**: Tight 1-paragraph closure (100–180w) for standard papers, or concise Conclusion + Limitation + Future Work. Never introduce new metrics or numbers in Conclusion.

### L3 — Problem Framing & Reviewer Defense → [L3-ideation-and-defense.md](./references/L3-ideation-and-defense.md)
- **Frame via Structural Contradictions**: Expose hidden homogeneity assumptions, mathematically ill-posed formulations, coupled/conflicting objectives, or cross-task fragmentation.
- **Counter-Intuitive Pilot Hook**: State the "obvious intuitive solution" first, then refute it with a pilot experiment, visual heatmap, or theoretical contradiction.
- **First-Principles Elevation**: Elevate every engineering block to cognitive/visual intuition, physical/geometric mechanism, or statistical principle—never describe a module as "we just add a Conv + Attention."
- **Pre-emptive Defense**: Anticipate and neutralize reviewer objections inside Method (`Remarks.`), Setup (fair resolution/backbone/param alignment), and Ablations (controlled replacement, equal-FLOPs/multi-scale traps, noise robustness).

### L4 — Evidence, Citations & Data Strategy → [L4-evidence-and-data.md](./references/L4-evidence-and-data.md)
- **3-Tier Citation Orchestration**: Cluster citations (3–6 papers) for landscape; surgical 1–2 paper critiques for direct rivals; cross-disciplinary / foundational classics (psychology, biology, 1980s–1990s theory, ViT/SAM) for authority.
- **5-Layer Visual Storytelling**: Self-contained Fig. 1 Teaser → Architecture with symbol-text alignment → White-box mechanism visuals (feature maps, Attention Rollout, toy numerical example, t-SNE) → Pareto/curves → Scripted qualitative grid (**tag challenge scenes + index exact row numbers**).
- **Quantitative Storytelling**: Report macro trends + headline relative % gains (or `ARG` across datasets). Always co-display efficiency (`Params / MACs / FPS`). Use the **7 Top-Journal Plays** in `L4` to frame suboptimal, tied, or anomalous numbers with scientific candor.

---

## 4. Standard Operating Workflow

Follow this 5-step sequence whenever executing a writing, polishing, or structuring request:

1. **Scope & Route**: Identify the target section(s), paper archetype (A–E), and language (default IEEE English; if the user asks for Chinese planning/outline first, design L3+L2 in Chinese before drafting English prose).
2. **Load Needed References**: Read only the relevant file(s) from `./references/` (`L1` for polishing/drafting prose, `L2` for outlining/structuring, `L3` for story/motivation/rebuttal, `L4` for experiments/figures/tables/citations).
3. **Lock Logic Skeleton First**: For full sections or rewrites, ensure every proposed module traces back to an explicit gap/observation and maps forward to a specific validation experiment.
4. **Draft or Polish**: Apply the exact L1 lexical/syntactic patterns, L2 micro-structures, L3 framing/defense, and L4 evidence phrasing. Keep placeholder brackets `[X]` when the user hasn't supplied exact numbers or citation keys—never fabricate results or citations.
5. **Validate with Linter & Audit Checklist**:
   - When producing an English draft >150 words, run the automated style check script (save draft temporarily or pipe text into it):
     ```bash
     python "<skill_dir>/scripts/style_lint.py" "<draft_file>"
     ```
     See [scripts/style_lint.py](./scripts/style_lint.py).
   - Verify the **5-Point Self-Audit**:
     - [ ] Mean sentence length ~19–26 words; no unmotivated >45w run-ons.
     - [ ] Zero banned AI-slop clichés, zero `!`, minimal em-dashes, proper `i.e.,` / `e.g.,` commas.
     - [ ] Every critique of prior work uses mechanism verbs (not emotional adjectives) and concedes prior progress first.
     - [ ] Every quantitative claim avoids raw table recitation and includes mechanistic attribution (`This can be attributed to...`).
     - [ ] For conference-to-journal extensions, past tense vs. present tense strictly separates prior vs. new contributions.
