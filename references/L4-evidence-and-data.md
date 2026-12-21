# L4: Citations, Visual Evidence & Quantitative Data Strategy

> Distilled material-orchestration rules from 10 IEEE TPAMI / TIP papers: how to deploy references, figures, qualitative grids, and numbers for maximum persuasion and credibility.

---

## 1. Three-Tier Citation Orchestration

Target full-paper citation density: **~20–30 citations per 1,000 prose words** (heaviest in Introduction & Related Work). Deploy citations in three deliberate tiers:

1. **Cluster Citations (Landscape Compression)**
   - Group 3–6 papers per paradigm to establish field scale quickly without bloating prose:
     > `multi-scale feature aggregation [12]–[15], edge-guided refinement [16]–[19], and cross-modal fusion [20]–[25].`
   - Delegate exhaustive historical coverage to recent authoritative surveys:
     > `For a more comprehensive literature review, please refer to recent surveys [X]–[Y].`
2. **Surgical Single-Paper Critiques (Sharp Contrast Anchors)**
   - Single out only the **1–3 closest SOTA rivals** for deep mechanism critique (even quoting their exact formulation in Method `Previous Formulation` or contrasting them point-by-point in `Remarks.`).
   - Prefer `MethodName [id] + verb` for high readability (use `[id] + verb` only when compressing dense Related Work paragraphs).
3. **Cross-Disciplinary & Foundational Authority Anchoring**
   - Strengthen conceptual legitimacy by pairing **domain/cognitive classics** (psychology, biological vision, *Nature Human Behaviour*, 1980s–1990s scale-space / Otsu / MoE / MCMC / Capsules theory) with **modern foundation-model momentum** (ViT, Swin, MAE, SAM/SAM2, Mask2Former, VPT).
   - **Recency Signaling in Tables**: Print the venue and year directly beside each competing method in main tables (e.g., `MethodA CVPR'2024`, `MethodB TPAMI'2025`) to visually certify up-to-date SOTA coverage.
   - **Protocol Borrowing**: Anchor training splits, resolutions, and metrics with `Following the standard protocol of [X], [Y], ...`. Self-cite prior group work purely as problem evolution or theoretical foundation.

---

## 2. The Five-Layer Visual Evidence Matrix

Never treat figures as decoration. Build a mutually reinforcing 5-layer visual stack:

1. **Layer 1 — Teaser Figure (`Fig. 1`)**: Choose the highest-leverage type for your archetype:
   - *Visual Failure vs. Win Grid* (RGB + aux + SOTA failures + Ours + GT)
   - *Paradigm / Conceptual Contrast Diagram* (old pipeline vs. unified/probabilistic/disentangled paradigm)
   - *Pilot Refutation Combo* (architecture variants + radar/bar chart proving naive unification fails)
   - **Self-Contained Caption Rule**: Write a 60–110 word caption explaining inputs, rivals, failure regions, and our key win so a skimming reviewer grasps the entire thesis from Fig. 1 alone.
2. **Layer 2 — Architecture & Module Diagrams (`Fig. 2–4`)**:
   - Mirror exact mathematical symbols used in Method (`F_i`, `M_i`, `⊗`, `⊕`).
   - Cross-reference sections inside captions (`More details can be found in Sec. 3.3.`).
3. **Layer 3 — White-Box Mechanism Visuals (The TPAMI Differentiator)**:
   - Prove internal modules actually do what your story claims:
     - Before/after feature heatmaps (state visualization method in caption, e.g., `channel-averaged and colorized via 'jet'; zoom in for details`).
     - Attention Rollout / multi-head spatial attention maps comparing `Baseline` vs. `Stage 1` vs. `Full`.
     - Feature-space t-SNE convergence plots (before vs. after consistency/mutual learning).
     - **3×3 Numerical Toy Example** for non-trivial math (consensus voting, routing, loss gradients) or 2D/3D loss gradient landscapes.
     - Hyperparameter visual sweep (exact columns illustrating under-partition → optimal → over-partition).
4. **Layer 4 — Multi-Threshold Curves & Efficiency Frontier Plots**:
   - **Pareto Bubble Plot** (`Accuracy vs. Error`, bubble radius = `Model Size / Params`, annotated `"better models lie in the upper-left corner"`) placed *before* dense SOTA tables to deliver an instant visual win.
   - **PR / F-measure / E-measure Curves** (plot our model as the **solid red line** visually sitting above all rivals) and **Dedicated-Metric Bar Charts** (pulling your headline diagnostic metric, e.g., FNR, out of big tables into its own spotlight chart).
5. **Layer 5 — Benchmark Statistics (For Dataset Papers)**:
   - Sample quality mosaic (showcasing delicate hollow/thin-boundary annotations) + 6-panel statistics matrix (scene/object long-tail, resolution, instance counts, size curves, local-contrast curves) + side-by-side **center-bias heatmaps** proving lower shortcut bias than legacy datasets.

---

## 3. Scripted Qualitative & Failure-Case Playbooks

### 3.1 Qualitative Comparison — "Scene-Tagging + Row-Number Walkthrough"
Never write vague praise like *"As shown in Fig. 6, our method generates better masks."* Follow this 2-step script:
1. **Group rows by explicit challenge tags with exact row indices**:
   > `Fig. 6 visualizes predictions across diverse challenging scenarios: small objects (1st–2nd rows), cluttered backgrounds with similar appearance (3rd–4th rows), low-contrast depth maps (5th row), and multiple occluded objects (6th–7th rows).`
2. **Zoom into 1–2 concrete visual details**:
   > `For the motorbike in the 1st row, our model selectively suppresses the distracting background board; for the hollow sculpture in the 2nd row, our method preserves fine internal boundaries whereas [Rival A] and [Rival B] suffer from severe over-segmentation.`
- Always end qualitative captions with a viewing cue (`Best viewed in color and zoomed in on screen.`).

### 3.2 Failure Cases — The 4-Step Candid Framing Method
1. **Scope Calibrator**: Note that complete failures are rare (`rarely produces completely incorrect masks`).
2. **Concrete Ambiguity Walkthrough**: Point to specific objects/rows (`confused by whether the pillow or the high-contrast bedframe is salient`).
3. **Shared-Burden Clause (Essential)**: Explicitly verify that competing SOTA fails on the exact same samples (`Likewise, other state-of-the-art methods also encounter difficulties on these samples.`).
4. **Objective External Attribution + Optional Counter-Example**: Attribute failure to annotation ambiguity, extreme weather/blur, or training-data scarcity—and optionally include one *successful* row of a similarly small/hard object to prove the failure is boundary-condition-driven rather than a fundamental model flaw.

---

## 4. Quantitative Data Storytelling Rules

### 4.1 The Anti-Table-Recitation Rule
**NEVER read a benchmark table cell by cell in prose.** Structure quantitative commentary in 3 compressed layers:
1. **Macro Win Summary**: `Outperforms all [N] competing methods on [5 out of 6] benchmarks across all four metrics.`
2. **Headline Shock Metric (Relative % or Direct Top-2 Showdown)**:
   - For small-scale error metrics (e.g., MAE), report **relative percentage reduction** (`reduces MAE by 33.3%`, `~10% relative improvement in average FNR`) rather than tiny raw decimals (`0.004`).
   - For flagship metrics, use direct Top-2 contrast (`0.793 vs. 0.731 on [Main Benchmark]`).
   - For multi-dataset ablation tables (10+ columns), append a rightmost **`ARG` (Average Relative Gain)** column so prose reports one crystal-clear aggregate percentage (`↑9.94%`, `↓15.46%`).
3. **Efficiency Co-Framing**: Always anchor accuracy alongside `Params / MACs / FPS` (`achieves superior accuracy while cutting MACs by ~25%` / `runs at ~60 fps without post-processing`). Use clear table visual coding: **Bold / Red-Green-Blue** for Top-3, or shaded highlight rows for beating full fine-tuning.

---

## 5. Seven Top-Journal Plays for Handling Suboptimal, Tied, or Anomalous Numbers

When your method is NOT #1 on every cell, **never hide or ignore it**. Pick the most scientifically honest play below:

1. **Trade-off Framing (Efficiency Offset)**
   - *When*: Slightly lower on 1–2 metrics, but much faster/lighter.
   - *Template*: `Although [Module] exhibits a slight accuracy drop on [Dataset A], it brings an approximate [25%] reduction in computational cost, highlighting a favorable balance between accuracy and efficiency.`
2. **Candid Hypothesis (+ Downstream Foreshadowing)**
   - *When*: An intermediate ablation module hurts one metric (e.g., MAE) while helping another.
   - *Template*: `However, [Module A] also introduces slightly higher MAE. One possible explanation is that [Module A] enriches feature diversity along with background noise—which is subsequently filtered out by [Module B] in Row 4.`
3. **Dataset-Characteristic Attribution**
   - *When*: Gains are muted or #2 on one specific dataset.
   - *Template*: `Except on [Dataset X]—which contains a higher ratio of noisy/background-residing samples where [CNN decoders / local priors] are less noise-sensitive—our method achieves consistent SOTA across all remaining benchmarks.`
4. **Dimension Pivot (Switch to Your Core Axis)**
   - *When*: Deterministic accuracy looks flat in an ablation (e.g., KL annealing / regularization).
   - *Template*: `While deterministic benchmark scores show marginal differences, Fig. X demonstrates that [Component] critically governs prediction diversity / boundary sharpness / uncertainty calibration.`
5. **Degraded-Still-Beats-SOTA Double Anchor**
   - *When*: An ablation variant drops compared to your Full model.
   - *Template*: `Although removing [Component] degrades performance relative to our full model, the ablated variant still consistently surpasses competing SOTA methods, confirming the strength of our core framework.`
6. **Parity-as-Robustness Flip**
   - *When*: Swapping raw input for a heavier preprocessed feature (e.g., HHA depth, extra optical flow) yields near-identical scores.
   - *Template*: `Replacing raw [input] with computationally heavier [HHA/flow] brings negligible gain, demonstrating that our architecture inherently extracts robust representations without costly preprocessing.`
7. **Bonus-Insight Flip & Objective Non-Convergence**
   - *When*: Adding a module unexpectedly *reduces* compute, or a competing loss/extreme hyperparameter fails to converge.
   - *Action*: Explain the pleasant surprise mechanistically (`adding DPE yields tighter foreground selection, thereby reducing selected tokens and MACs`); mark divergent baselines objectively (`—: Unable to converge`) and attribute neutrally to scenario/training-setting mismatch.
