# L1: Surface Language & Stylometry Playbook

> Empirically distilled from 10 IEEE TPAMI / TIP CV papers (**67,555 prose words**, **3,000 sentences**).

---

## 1. Quantitative Stylometry Targets

| Dimension | Corpus Baseline | Target Writing Range | Red Flag |
| :--- | :--- | :--- | :--- |
| Mean sentence length | **22.7 words** | 19–25 words | >29w (bloated) or <15w (choppy) |
| Median sentence length | **21.0 words** | 18–23 words | — |
| Short (`<=15w`) / Medium (`16–28w`) | **28.6% / 47.4%** | Combined **70–80%** | >12% very long (`>42w`; baseline 5.5%) |
| Active first-person (`we/our/us`) | **39.2% of sents** | 30–50% of sents | <15% (overly stiff) or >65% (repetitive) |
| Passive voice estimate | **20.0% of sents** | 15–26% of sents | >35% (bureaucratic) |
| Citation density (full paper) | **22.5 / 1k words** | 18–32 / 1k words | Under-cited Intro/Related Work |
| Parentheses `(...)` | **78.3 / 10k words** | High (glosses, refs, dims) | Nested parentheses `((...))` |
| Colons `:` | **54.6 / 10k words** | High (run-in headings, eqs) | — |
| Quotation marks `"..."` | **17.8 / 10k words** | Moderate (terms/labels only) | Decorative/sarcastic quotes |
| `i.e.,` vs. `e.g.,` | **8.9 vs. 4.4 / 10k** | `i.e.,` ≈ 1.5–2× `e.g.,` | Missing trailing comma (`i.e.` without `,`) |
| Semicolons `;` | **8.7 / 10k words** | Low–Moderate (enumerations) | Overused in simple prose |
| Em-dashes `—` / `--` | **3.3 / 10k words** | **Rare** (<5 / 10k) | LLM habit (>15 / 10k) |
| Question marks `?` | **0.6 / 10k words** | **Near zero** (strategic only) | Casual rhetorical questions |
| Exclamation marks `!` | **0.1 / 10k words** | **Strictly 0** | Any `!` in prose |

---

## 2. Functional Lexical & Collocation Banks

### 2.1 Conceding Prior Progress (Mandatory Before Critique)
- `have achieved significant progress / remarkable success / profound advancements`
- `exhibited promising results`, `garnered increasing attention`, `become a prevailing trend`
- `As a successful attempt, ...`, `Despite these advancements / proven effectiveness, ...`

### 2.2 Problem Diagnosis (Mechanism Consequences, Never Emotional Adjectives)
- **Diagnostic verbs**: `struggle to`, `fail to`, `neglect`, `overlook`, `disregard`, `suffer from`, `hinder`, `impede`, `yield suboptimal performance`, `deviate from`, `incur additional overhead`, `be susceptible to`, `be powerless for`, `be relatively ill-posed`, `limit the potential gains`, `lead to compounded errors`
- **Precision limiters (weakening prior scope neutrally)**: `still`, `merely` (`merely inserted as`), `simply` (`simply splits / concatenates`), `solely`, `indiscriminately`, `undifferentiated`, `remains under-explored / under-studied`, `rarely been discovered`, `with few methods explicitly leveraging`

### 2.3 Motivation, Insight & Proposal Verbs
- **Motivation anchors**: `Our motivation comes from the observation that...`, `Inspired by ...`, `Drawing inspiration from ...`, `Motivated by ...`, `To this end,`, `In view of this,`, `To address / tackle / alleviate / mitigate / overcome this limitation,`, `From a new perspective,`, `To strike a favorable trade-off between A and B,`
- **Proposal verbs**: `propose`, `present`, `introduce`, `design`, `develop`, `formulate ... as ...`, `tailor`, `leverage / exploit / utilize`, `dubbed / termed / named`
- **Domain-specific mechanism verbs**:
  - *Feature extraction / fusion*: `excavate`, `mine`, `distill`, `calibrate`, `harmonize`, `aggregate`, `refine`, `enrich`, `strengthen`, `reinforce`, `suppress`, `preserve`, `complement`
  - *Decoupling / structural surgery*: `disentangle`, `decouple`, `bifurcate`, `segregate`, `disassemble`, `pull together / push apart`
  - *Prompting / adaptation*: `re-modulate`, `enforce ... focusing on`, `shift the distribution`, `freeze`, `attach`, `inject`
  - *Biomimetic / cognitive*: `mimic`, `imitate`, `emulate`, `simulate`, `mirror`
  - *Benchmark / paradigm launch*: `launch`, `abandon the paradigm of "..."`, `break through`, `re-examine`, `bridge this gap`

### 2.4 Method Dataflow Signposts (Zero-Ambiguity Tensor Flow)
- **Sequence**: `To begin with / Firstly` → `Then / Next / Subsequently / Following which` → `Once obtaining [X],` → `Concurrently / Simultaneously` → `Finally / Ultimately`
- **Elaboration**: `Specifically,`, `To be specific,`, `Formally,`, `Technically,`, `In this way,`, `In such a way,`, `On top of this,`, `Accordingly,`
- **Math links**: `Given [input], we apply/feed [op], yielding / resulting in [output].` / `The overall process can be formulated as: [Eq.], where [sym] denotes ...`

### 2.5 Result Assertion (Boosting) vs. Scientific Caution (Hedging)
- **Boosting (use ONLY on verified numbers & positioning)**:
  - `consistently and significantly surpasses`, `outperforms ... by a large margin`, `performs favorably against ...`, `sets new state-of-the-art records on ...`, `clearly / markedly / substantially better`, `unequivocally demonstrates`, `without any post-processing tricks`, `without bells and whistles`, `To the best of our knowledge, we are the first to ...`
- **Hedging (MANDATORY for causal explanations, failure attributions, and extrapolations)**:
  - `This can be attributed to ...`, `One possible explanation / illustration is that ...`, `We hypothesize / speculate that this issue stems from ...`, `This may be due to ...`, `empirically found`, `relatively`, `to some extent`, `tend to`, `potentially`, `may not be adaptive enough`

---

## 3. Six High-Frequency Reusable Sentence Skeletons

1. **Concede-Pivot-Gap**:
   > `Although/Despite [prior work] having achieved remarkable progress in [task], they still struggle to [specific mechanism failure] due to [root cause].`
2. **Prior-Flaw-Cascade (`which` + `thereby`)**:
   > `Previous [X] generally [do A] indiscriminately without [B], which can lead to [flaw 1], thereby [V-ing flaw 2].`
3. **Inspiration-Proposal-Mechanism-Payoff**:
   > `Inspired by [human vision / physical prior / observation], we propose [Module/Model], which leverages [mechanism] to [goal 1], thereby [V-ing goal 2].`
4. **Boundary-Drawing Contrast**:
   > `Different from / Unlike [Method X] that simply [old op], our [Module] [new op] to [effect], leading to [gain].`
5. **Trade-off Closure**:
   > `This [design/strategy] thus strikes a favorable trade-off between [detection accuracy / representation capacity] and [computational efficiency].`
6. **Headline Quantitative Report**:
   > `As shown in Tab. X, our proposed [Model] consistently and significantly surpasses previous SOTA methods across [N] benchmarks without any post-processing tricks.`

---

## 4. Punctuation, Formatting & Tense Rules

- **Run-in Headings (Eliminate Walls of Text)**: Inside Related Work, Method, and Experiments, start semantic sub-blocks with bold or italic run-in labels + period/colon (e.g., `**Multi-Modal Fusion.**`, `**Remarks.**`, `**Quantitative Comparison:**`, `**Robustness against Depth Noise:**`).
- **Parenthetical Compression**: Keep the main clause to a single crisp causal chain; pack secondary details into `(...)`—specifically: figure/table pointers `(as shown in Fig. 1)`, row indices `(1st–3rd rows)`, definitions `(i.e., ...)`, examples `(e.g., ...)`, and paired contrasts `(ID: 2 vs. ID: 8)`.
- **Quotation Marks — 3 Strict Uses Only**:
  1. Labeling a critiqued old paradigm (`the paradigm of "restoration before detection"`).
  2. Coining or qualifying a metaphorical/technical term (`"over-confident" model`, `"feature-consistency"`, `"zoom" scales`).
  3. Referencing exact table/figure variant names (`denoted by "Base"`, `column "CA"`).
- **Questions**: Prefer calm declarative/indirect questions (`How to model [X] remains an open question.` / `How to identify [X] is challenging.`). Only use explicit numbered questions (`1) How to ...? 2) How to ...?`) as a deliberate Introduction climax—and immediately answer them 1-to-1 in the next paragraph (`Firstly, ... Secondly, ...`).
- **Tense Law**:
  - *Standard Paper*: Present tense for our method, equations, figures, tables, and conclusions; past tense for specific cited studies (`Liu et al. [X] proposed...`); present perfect (`have shown`) for field trends.
  - *Conference → Journal Extension*: **Past tense** strictly for the prior conference model (`In [Prior], we developed...`, `our [Prior] proved to...`); **present tense** strictly for the new journal extension (`In this work, we further propose...`, `we design...`). Never mix tenses across the boundary.

---

## 5. Anti-AI-Slop Blacklist & TPAMI Replacements

| Avoid (LLM / Blog Cliché) | Use Instead (Authentic TPAMI Style) |
| :--- | :--- |
| `delve into` / `dive deep into` | `investigate` / `explore` / `analyze` / `examine` |
| `in the ever-evolving landscape of` | `Recently, [Task] has garnered increasing attention...` |
| `game-changing` / `revolutionary` / `groundbreaking` | `effective` / `pioneering` / `unified` / `superior` |
| `underscore / highlight the pivotal / paramount role` | `prove to be a crucial factor for` / `play an essential role in` |
| `tapestry` / `realm` / `myriad` / `plethora` | `range` / `domain` / `numerous` / `various` |
| `seamlessly bridges the gap` (overused) | `alleviates the discrepancy between` / `unifies` |
| `Furthermore, it is worth noting that` (repeated) | `Notably,` / `In addition,` / `Moreover,` / `Note that` |
| `—` (heavy em-dash parentheticals) | `(...)` or `, i.e., ...` or `, which ...` |
| `Not only does X..., but it also...` (every paragraph) | `X [verb A], while simultaneously [V-ing B].` |
