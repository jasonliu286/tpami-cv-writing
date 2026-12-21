# L2: Document Architecture & Section Blueprints

> Reusable structural blueprints distilled from 10 IEEE TPAMI / TIP CV papers across 5 paper archetypes.

---

## 1. Title Formulas (5 Proven Archetypes)

1. **`[Acronym]: [Core Mechanism] for [Task]`** — Sharp & memorable (e.g., *CamoFormer: Masked Separable Attention for Camouflaged Object Detection*).
2. **`[Acronym]: [Task] via [Core Principle/Mechanism]`** — Mechanism-forward (e.g., *HiDAnet: RGB-D Salient Object Detection via Hierarchical Depth Awareness*).
3. **`[Prior++]: [Value Adjectives] [Full Prior Name]`** — Journal extension branding (`++` inherits equity; subtitle states exact delta, e.g., *VST++: Efficient and Stronger Visual Saliency Transformer*).
4. **`[Core Paradigm/Method] for [Universal/Plural Task] (and Beyond)`** — High-altitude generalization (e.g., *Explicit Visual Prompting for Universal Foreground Segmentations*; *Disentangled Cross-Modal Transformer for RGB-D Salient Object Detection and Beyond*).
5. **`[Action-Verb Slogan]: A Large-Scale Benchmark and Baseline for [New Task]`** — Dataset + Baseline launch (e.g., *Breaking Barriers, Localizing Saliency: A Large-Scale Benchmark and Baseline for Condition-Constrained Salient Object Detection*).

---

## 2. Abstract Blueprint (7–10 Sentences, ~180–240 Words)

### Standard 5-Slot Funnel
1. **Slot 1 — Context / Gap Hook (1–2 sents)**: State task challenge OR immediately expose a hidden flaw in existing paradigms (skip textbook definitions when the task is well-known).
2. **Slot 2 — Insight & Core Proposal (1 sent)**: `Inspired by [X] / To this end, we propose [Framework], dubbed [Acronym], to [core goal].`
3. **Slot 3 — Component Breakdown (2–4 sents)**: Walk through modules in strict dataflow order (`First ... Then ... Further ...`) OR inline-numbered (`1) ... 2) ... 3) ...`) OR binary contrast (`The former ... The latter ...`).
4. **Slot 4 — Evaluation Scope & Headline Hook (1–2 sents)**: State benchmark scope + ONE memorable quantitative hook (e.g., `~25% reduction in MACs`, `~10% relative improvement in average FNR`, `~5% relative gain across all benchmarks`).
5. **Slot 5 — Release Statement (optional final sent)**: `Our code and models are publicly available at [URL].`

### Archetype Abstract Variants
- **Conference → Journal Extension**: Split **35% / 65%**. S1–S4 summarize the prior conference version in **past tense**; S5 pivots via `Building upon [Prior], we further propose an efficient and stronger version, i.e., [New], to overcome these shortcomings from the perspectives of [A, B, C].` in **present tense**.
- **Conceptual Reframing**: Spend S2–S4 **explicitly defining your new concept** (e.g., `micro level` & `macro level`, or `distribution estimation` vs. `point estimation`) right inside the Abstract.
- **Benchmark + Baseline**: Use symmetric `On the one hand, we construct [Dataset] ...` + `On the other hand, we abandon the paradigm of "[Old]" and instead propose [Baseline] ...`.
- **Mechanism + "and Beyond"**: End with an explicit transfer sentence (`Additionally, our [modules] serve as plug-and-play components that boost [other tasks/architectures].`).

---

## 3. Introduction Blueprint (5-Act Arc)

### Act 1: Opening Hook (Choose 1 of 4)
1. **Application → Task Convergence**: Downstream real-world value (autonomous driving, medical, robotics) → task definition.
2. **Natural / Cognitive Scene**: Vivid biological or perceptual phenomenon (camouflage in nature, human visual attention / zooming) → computational challenge.
3. **Open-World Reality Check**: Contrast clean lab benchmarks vs. harsh open environments (low-light, underwater, rain/fog) → immediate visual failure proof in Fig. 1.
4. **Direct Technical Evolution**: Brief arc from handcrafted → CNN (locality limit) → Transformer (global modeling) → zoom straight into remaining structural bottlenecks.

### Act 2: Mainstream Acknowledgement & Escalating Gap
- Categorize existing works cleanly (2–4 paradigms), concede their progress (`achieved remarkable progress`), then drill down via a **2-step or 3-step funnel**:
  - *Macro limit* (`However, ...`) → *Specific operator/assumption flaw* (`Specifically, [Method X] simply ...`) → *Empirical/Visual Proof* (`As shown in Fig. 1, ...`).
- **Power Move (Pilot Study Refutation)**: State that you first tried the obvious unified/naive fix, then cite Fig. 1 (architecture + radar/bar chart) proving it degrades due to conflicting objectives.
- **Power Move (Climactic Questions)**: End the gap section with 2–3 numbered core questions (`1) How to ...? 2) How to ...?`) and answer them 1-to-1 in Act 4 (`Firstly, ... Secondly, ...`).

### Act 3: Teaser Fig. 1 Coordination (Dual-Use Principle)
Never make Fig. 1 purely decorative. Anchor it to **two points in the Introduction**:
- First, cite Fig. 1 in Act 2 to **falsify** prior methods or visualize the hidden flaw (attention noise, over-confident prediction, degraded scene failure).
- Second, cite Fig. 1 in Act 4 to **validate** your paradigm shift or visual improvement.

### Act 4: Core Insight, Solution Mapping & Extension Delta
- Bridge with `Inspired by this observation, we ...` or `To address the aforementioned issues, we ...`.
- Briefly map each module directly back to one specific gap raised in Act 2.
- **For Conference → Journal Extensions**: Include a dedicated **Extension Delta** paragraph/block:
  - Template: `A preliminary version of this work was published in [Conf]. In this paper, we substantially extend our conference version in the following aspects: First, ... Second, ... Third, ...`
  - Or split the Contributions list into **two explicit blocks**: *"In our previous [Prior], we mainly had three contributions... In this work, we further make the following contributions:"* (past tense vs. present tense).

### Act 5: Contributions & Optional Roadmap
- **3–5 Bulleted Contributions**, ordered strictly as:
  1. Problem discovery / new paradigm / benchmark (highest-altitude item first).
  2. Core mechanism / module 1 (+ what flaw it fixes).
  3. Architecture integration / module 2 / loss or metric.
  4. Extensive experiments + efficiency / cross-task generalization (`plug-and-play`, `~60 fps`, `N benchmarks`).
- Optional final 2-line journal roadmap: `The remainder of this paper is organized as follows. Section 2 reviews...`

---

## 4. Related Work Blueprint

1. **Reverse-Taxonomy Rule**: Never write a chronological dump. Create 2–4 subsections that **mirror your paper's exact contribution axes** (e.g., Target Task + Core Technique + Competing Paradigm / Generic Models).
   - *Unification trick*: If proposing a universal framework across $K$ subtasks, deliberately give each subtask its own short subsection to visually emphasize field fragmentation.
2. **Survey Offloading**: Open or close broad subsections with `"For a more comprehensive review, please refer to recent surveys [X]–[Y]."` to save space without seeming ignorant.
3. **Mandatory Section-Ending Pivot ("Concede → Differentiate → Draw Boundary")**: Every single subsection MUST end with 1–2 sentences separating your work from the reviewed group:
   - `Despite these advances, existing methods [shared blind spot]. In contrast, we [our distinct mechanism].`
   - `While we acknowledge the superiority of [Generic Model], there remains a substantial gap when applying it to [Task] owing to [reason].`
   - `However, none of these methods explicitly investigate [our core axis], thus limiting [consequence].`
4. **Optional `Uniqueness of Our Solutions` Subsection**: For paradigm-shift papers, add a dedicated final Related Work subsection explicitly comparing your formulation against the 2–3 closest theoretical cousins.

---

## 5. Method & Benchmark Blueprints

### Standard Method Skeleton
`3.1 Overview (or Conceptual Design / Preliminaries)` → `3.2–3.4 Core Modules (ordered by dataflow)` → `3.5 Loss / Optimization` → *(Optional: `Sec. 4 Dedicated Metric` or `Output Estimation`)*.

### High-Readability Prefaces (Use When Appropriate)
- **`Conceptual Design` (Zero-Equation Preface)**: Explain the big-picture intuition and module division in pure prose before introducing any equations.
- **`Preliminaries` / `Previous Formulation Critique`**: Write the baseline/rival formula (Eq. 1–2) explicitly, show where it fails mathematically or visually, then derive your modified formula right underneath.

### Single-Module 4-Beat Micro-Structure
1. **Beat 1 — Motivation Link (1–2 sents)**: Why isn't a naive operation (concatenation, GAP, standard self-attention) enough here?
2. **Beat 2 — Intuition / Baseline Bridge**: Anchor on a familiar concept or human/physical prior.
3. **Beat 3 — Formalization**: Declare tensor shapes (`F ∈ R^{C×H×W}`) → equation(s) → `where [symbol] denotes ...` covering **every** new symbol. For iterative procedures, add `Algorithm 1`; for subtle probabilistic/routing math, add a small numerical **Toy Example** figure.
4. **Beat 4 — Design Rationale & Defense**: Explain key engineering choices (activation, normalization, train-vs-test difference, complexity $O(\cdot)$ comparison).
   - **Power Move (`Remarks.` Block)**: End key module subsections with a bold **`Remarks.`** paragraph explicitly distinguishing your module from the 1–3 closest SOTA modules (`(A) ...; (B) ...;`) and forward-linking to the exact controlled-replacement ablation table (`verified in Sec. V-C, Tab. IX`).

### Benchmark Section Skeleton (Archetype E)
1. **Dataset Construction**: `Collection` (multi-source + manual filtering criteria) → `Annotation` (annotator count, explicit labeling protocol like *"First Glance Judgment"*, multi-annotator consensus / QA) → `Splits` (stratified by scene/condition).
2. **Specifications & Statistics**: Compare quantitatively against prior benchmarks across 5–6 axes (scale, categories, resolution, object count, size distribution, contrast/center-bias heatmaps).

---

## 6. Experiments Blueprint

### Standard Section Order
1. `Datasets & Evaluation Metrics` (cite evaluation protocols; define any new metric clearly).
2. `Implementation Details` (backbone, input size, optimizer, LR schedule, batch size, GPU, training epochs, inference FPS/MACs; explicit fairness statement: no post-processing/TTA).
3. `Comparison with SOTA` (Quantitative grouped tables → curves/Pareto plots → scripted Qualitative grid). *(Variant: place Ablation before SOTA in journal extensions to validate new deltas first.)*
4. `Ablation Study & Method Analysis` (3 tiers):
   - **Tier 1 (Incremental Addition)**: Baseline → +A → +A+B → Full.
   - **Tier 2 (Controlled Replacement)**: Freeze backbone, decoder, and training recipe; swap ONLY your module with 2–4 competing SOTA modules.
   - **Tier 3 (Internal Mechanism & Sensitivity)**: Hyperparameter sweeps (showing saturation/inflection points), alternative loss variants, and white-box feature/attention visualizations.
   - *Extension rule*: Explicitly state that prior conference ablations are omitted and the prior model serves as the new baseline.
5. `Generalization / Stress Testing / Failure Cases`: Cross-dataset, cross-modal (e.g., RGB-T), plug-and-play transfer to another task/backbone, synthetic noise stress test, attribute-wise breakdown, and dedicated `Failure Cases`.

### The 4-Step Ablation Paragraph Template
1. **Setup/Question**: `To validate the effectiveness of [Component/Hyperparameter], we [remove/replace/vary X] and report results in Tab. Y.`
2. **Trend/Inflection**: Highlight the overall trajectory and sweet spot (`improves markedly from A to B, then saturates/drops at C`), avoiding cell-by-cell reading.
3. **Mechanistic Attribution (Crucial)**: Explain *why* (`This can be attributed to ...` / `The main reason is that ...`).
4. **Design Lock-in**: `Therefore, we set [param = value] as the default to strike a balance between performance and efficiency.`

---

## 7. Conclusion / Limitation / Future Work Blueprints

Choose one of 3 closing styles (never introduce new metrics or numbers here):
1. **Crisp 1-Paragraph Summary (100–180w, most common when `Failure Cases` is in Experiments)**: Restate problem/extension scope → compress core insight & modules → summarize empirical superiority → 1-sentence broader applicability outlook.
2. **Engineering Trade-off + Outlook (3–4 short paragraphs)**: Recap framework → recap ablations & transfer → candidly frame limitations as trade-offs (e.g., parameter count vs. training cost) → concrete next research directions (new tasks, multi-annotator benchmarks).
3. **Explicit Three-Part Ending (`Conclusion` / `Limitations` / `Future Work`)**: Keep `Limitations` concrete and honest (e.g., multi-scale inference cost or extreme blur/weather), and turn every single limitation directly into an actionable `Future Work` item (e.g., scale distillation, compact routing, blur-kernel priors).
