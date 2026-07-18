# Awesome Self-Distillation for LLMs &amp; VLMs [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

[![License: CC0-1.0](https://img.shields.io/badge/License-CC0%201.0-lightgrey.svg)](LICENSE)
![Papers](https://img.shields.io/badge/papers-422-blue.svg)
![Core methods](https://img.shields.io/badge/core%20self--distillation-361-brightgreen.svg)
![Last update](https://img.shields.io/badge/updated-2026--07-informational.svg)

> A curated, continuously updated list of **self-distillation** methods for **large language models (LLMs)** and **vision-language models (VLMs)**, where the teacher signal is produced by the **same model lineage** as the learner. Covers 2023 through 2026: the live policy, a stopped-gradient copy, an EMA copy, an earlier checkpoint, a separately-prompted role of the same base model, or the same model under privileged context.

This list is the companion resource to the survey **[Learning From Oneself: Self-Distillation for Large Language and Vision-Language Models](../main.pdf)** by Ahmed Heakl (MBZUAI). Every entry is drawn from the survey's verified corpus: each paper has an arXiv id, DOI, or proceedings page that was opened and confirmed to exist. Papers marked ⭐ are the survey's *seed / foundational methods*; most other core entries are also discussed or grouped in the survey.

**What counts as self-distillation here.** A model teaches itself: the teacher may be the same live model, a frozen or EMA copy, an earlier checkpoint, a separately-prompted role of the same base model, or the same model conditioned on *privileged information* (the answer, a verifier signal, a target box, a retrieved memory). We include RL-based, SFT-based, preference-based, representation-level, and inference-time variants. We exclude ordinary two-model distillation unless it is needed as context.

## How to read this list

Each entry shows a one-line contribution followed by two tags and its links:

- **Teacher tag** — where the teaching signal comes from: `privileged-context` · `EMA-teacher` · `frozen/earlier` · `self-play` · `self-revision` · `internal-view` · `self-generated` · `self-copy`.
- **Signal tag** — what is matched/optimized: `RL+distill` · `RL` · `logit-KL` · `representation` · `preference` · `trajectory` · `self-training` · `memory` · `self-distill`.
- ⭐ marks a **seed / foundational method** highlighted in the companion survey.

Papers are grouped by **primary application domain** and sorted newest first. Alternate views: **[by year](by-year.md)** · **[by venue](by-venue.md)**.

### ⭐ Start here — the foundational on-policy self-distillation line

If you are new to the area, read these four first (all in the survey's Section 6):

| Method | Idea in one line | Links |
|---|---|---|
| **OPSD** | Conditions the same model on a *verified solution* and matches its full next-token distribution on the student's own rollouts. | [abs](https://arxiv.org/abs/2601.18734) · [code](https://github.com/siyan-zhao/OPSD) |
| **SDPO** | Turns textual environment feedback (or a successful peer attempt) into dense token credit through a feedback-conditioned self-teacher. | [abs](https://arxiv.org/abs/2601.20802) |
| **RLSD** | Uses verifier reward for the *update direction* and privileged teacher disagreement only for *token magnitude*. | [abs](https://arxiv.org/abs/2604.03128) |
| **SD-Zero** | Trains a revision role from binary outcomes, then distills that role back into the first response. | [abs](https://arxiv.org/abs/2604.12002) |

## Contents

- [Surveys & Analyses](#surveys--analyses)
- **Core methods by domain**
  - [Reasoning, Math & Code](#reasoning-math--code) (96)
  - [Agents, Tools & Interaction](#agents-tools--interaction) (84)
  - [Vision-Language & Multimodal](#vision-language--multimodal) (108)
  - [Safety, Alignment & Unlearning](#safety-alignment--unlearning) (24)
  - [Multilingual](#multilingual) (4)
  - [Diffusion & Generative Models](#diffusion--generative-models) (2)
  - [Efficiency & Compression](#efficiency--compression) (9)
  - [Adaptation & Continual Learning](#adaptation--continual-learning) (7)
  - [General Language Modeling](#general-language-modeling) (27)
- [Background & Adjacent Work](#background--adjacent-work)
- [Statistics](#statistics)
- [Contributing](#contributing)
- [Citation](#citation)
- [License](#license)

## Surveys & Analyses

Related surveys and analysis papers to read alongside this list. The companion survey (**[Learning From Oneself: Self-Distillation for Large Language and Vision-Language Models](../main.pdf)**) positions itself against these.

- **A Survey on Hint-Based RLVR: Overcoming Zero-Advantage Failures with External Textual Signals** — Required related survey for positioning, not a primary self-teaching method.<br>
  <sub>Wenyuan Zhang et al. · arXiv 2026 · [page](https://doi.org/10.20944/preprints202606.1050.v1) · [doi](https://doi.org/10.20944/preprints202606.1050.v1) · [code](https://github.com/WYRipple/Awesome-Hint-Based-RL)</sub>
- **⭐ A Brief Overview: On-Policy Self-Distillation In Large Language Models** — Overview paper used for positioning rather than counted as a new method.<br>
  <sub>Fangming Cui et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.18141) · [pdf](https://arxiv.org/pdf/2605.18141)</sub>
- **The Many Faces of On-Policy Distillation: Pitfalls, Mechanisms, and Fixes** — Empirical synthesis of OPD/OPSD mechanisms and failures, not a new central method.<br>
  <sub>Siqi Zhu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.11182) · [pdf](https://arxiv.org/pdf/2605.11182) · [code](https://github.com/ulab-uiuc/Open-On-Policy-Distillation)</sub>
- **A Survey of On-Policy Distillation for Large Language Models** — This is a survey, overview, or empirical synthesis used for positioning rather than counted as a new core method.<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.00626) · [pdf](https://arxiv.org/pdf/2604.00626)</sub>
- **Progress or Regress? Self-Improvement Reversal in Post-training** — Failure analysis of self-improvement reversal.<br>
  <sub>ICLR 2025 · [ICLR](https://iclr.cc/virtual/2025/poster/29657)</sub>
- **Mind the Gap: Examining the Self-Improvement Capabilities of Large Language Models** — Analysis of the generation-verification gap.<br>
  <sub>ICLR 2025 · [ICLR](https://iclr.cc/virtual/2025/poster/28441)</sub>
- **Can LLMs Correct Themselves? A Benchmark of Self-Correction in LLMs** — Benchmark rather than a new self-teaching method.<br>
  <sub>NeurIPS 2025 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ec07904adc847a45f53dceb44078f8f0-Abstract-Datasets_and_Benchmarks_Track.html)</sub>
- **VISCO: Benchmarking Fine-Grained Critique and Correction Towards Self-Improvement in Visual Reasoning** — Visual critique-and-correction benchmark rather than a new training method.<br>
  <sub>CVPR 2025 · [abs](https://arxiv.org/abs/2412.02172) · [pdf](https://arxiv.org/pdf/2412.02172) · [CVPR](https://openaccess.thecvf.com/content/CVPR2025/html/Wu_VISCO_Benchmarking_Fine-Grained_Critique_and_Correction_Towards_Self-Improvement_in_Visual_CVPR_2025_paper.html)</sub>
- **Large Language Models Cannot Self-Correct Reasoning Yet** — Negative result used to define the limits of intrinsic self-correction.<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2310.01798) · [pdf](https://arxiv.org/pdf/2310.01798) · [ICLR](https://iclr.cc/virtual/2024/poster/18956)</sub>

## Core methods by domain

### Reasoning, Math & Code

<sub>96 papers</sub>

- **⭐ On-Policy Self-Distillation with Sampled Demonstrations Reduces Output Diversity** — Uses same-lineage or self-generated signal with RL plus dense distillation for reasoning or general LLM. `self-copy` `logit-KL`<br>
  <sub>Andrei Liviu Nicolicioiu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.26091) · [pdf](https://arxiv.org/pdf/2606.26091)</sub>
- **⭐ RLCSD: Reinforcement Learning with Contrastive On-Policy Self-Distillation** — Uses privileged same-model view with RL plus dense distillation for reasoning or general LLM. `privileged-context` `RL`<br>
  <sub>Leyi Pan et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.11709) · [pdf](https://arxiv.org/pdf/2606.11709) · [code](https://github.com/THU-BPM/RLCSD)</sub>
- **⭐ Internalize the Temperature: On-Policy Self-Distillation as Policy Reheater for Reinforcement Learning** — Uses privileged same-model view with representation matching for reasoning or general LLM. `privileged-context` `RL`<br>
  <sub>Xuewei Yang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.00755) · [pdf](https://arxiv.org/pdf/2606.00755)</sub>
- **⭐ Skill-Conditioned Gated Self-Distillation for LLM Reasoning** — Uses self-revision or hindsight view with RL plus dense distillation for code or formal reasoning. `privileged-context` `logit-KL`<br>
  <sub>Jiazhen Huang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.28791) · [pdf](https://arxiv.org/pdf/2605.28791) · [code](https://github.com/walawalagoose/SGSD)</sub>
- **⭐ Anti-Self-Distillation for Reasoning RL via Pointwise Mutual Information** — Uses privileged same-model view with RL plus dense distillation for reasoning or general LLM. `privileged-context` `self-distill`<br>
  <sub>Guobin Shen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.11609) · [pdf](https://arxiv.org/pdf/2605.11609) · [code](https://github.com/FloyedShen/AntiSD)</sub>
- **⭐ Self-Distillation Zero: Self-Revision Turns Binary Rewards into Dense Supervision** — Uses self-revision or hindsight view with RL plus dense distillation for code or formal reasoning. `self-copy` `logit-KL`<br>
  <sub>Yinghui He et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.12002) · [pdf](https://arxiv.org/pdf/2604.12002)</sub>
- **⭐ Why Does Self-Distillation (Sometimes) Degrade the Reasoning Capability of LLMs?** — Uses same-lineage or self-generated signal with sequence or behavior matching for reasoning or general LLM. `self-copy` `self-distill`<br>
  <sub>Jeonghye Kim et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.24472) · [pdf](https://arxiv.org/pdf/2603.24472) · [code](https://github.com/beanie00/self-distillation-analysis)</sub>
- **⭐ Self-Distilled Reasoner: On-Policy Self-Distillation for Large Language Models** — One LLM is teacher and student under different contexts. The teacher sees verified privileged reasoning while supervising the student's own rollouts. This is the supplied OPSD baseline. `privileged-context` `logit-KL`<br>
  <sub>Siyan Zhao et al. · ICML 2026 · [abs](https://arxiv.org/abs/2601.18734) · [pdf](https://arxiv.org/pdf/2601.18734) · [OpenReview](https://openreview.net/forum?id=Jpxfof0EaS) · [ICML](https://icml.cc/virtual/2026/poster/64784) · [code](https://github.com/siyan-zhao/OPSD)</sub>
- **Consensus as Privileged Context for Label-Free Self-Distillation** — Uses privileged same-model view with preference or ranking for alignment or safety. `privileged-context` `logit-KL`<br>
  <sub>John Gkountouras et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.13643) · [pdf](https://arxiv.org/pdf/2607.13643)</sub>
- **Diagnosing and Mitigating Thinking Collapse in On-Policy Self-Distillation** — Self-teaching with same-model self copy, via token or logit distribution matching. `self-copy` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2607.10805) · [pdf](https://arxiv.org/pdf/2607.10805)</sub>
- **Geometric Self-Distillation for Reasoning Generalization** — Self-teaching with same model under privileged, feedback, or hindsight context, via token or logit distribution matching. `privileged-context` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2607.06855) · [pdf](https://arxiv.org/pdf/2607.06855)</sub>
- **Self-Review Reinforcement Learning (SRRL) with Cross-Episode Memory and Policy Distillation** — Uses self-revision or hindsight view with RL plus dense distillation for reasoning or general LLM. `privileged-context` `self-distill`<br>
  <sub>Muhammad Zain Amin et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.05541) · [pdf](https://arxiv.org/pdf/2607.05541)</sub>
- **Rethinking On-Policy Self-Distillation for Thinking Models** — Uses privileged same-model view with sequence or behavior matching for reasoning or general LLM. `privileged-context` `representation`<br>
  <sub>Simran Kaur et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.05184) · [pdf](https://arxiv.org/pdf/2607.05184)</sub>
- **dOPSD: On-Policy Self-Distillation for Diffusion Language Models** — Uses privileged same-model view with RL plus dense distillation for diffusion language model. `privileged-context` `logit-KL`<br>
  <sub>Phuong Tuan Dat et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.04428) · [pdf](https://arxiv.org/pdf/2607.04428) · [code](https://github.com/tuandattt/dOPSD)</sub>
- **Purified OPSD: On-Policy Self-Distillation Without Losing How to Think** — Uses privileged same-model view with sequence or behavior matching for reasoning or general LLM. `privileged-context` `logit-KL`<br>
  <sub>Zhanming Shen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.02234) · [pdf](https://arxiv.org/pdf/2607.02234)</sub>
- **Procedural Memory Distillation: Online Reflection for Self-Improving Language Models** — Uses self-revision or hindsight view with RL plus dense distillation for code or formal reasoning. `privileged-context` `self-distill`<br>
  <sub>Ye Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.01480) · [pdf](https://arxiv.org/pdf/2607.01480)</sub>
- **The Verifier is the Curriculum: Execution-Gated Self-Distillation for Cross-Family Game Generation** — Uses same-lineage or self-generated signal with sequence or behavior matching for code or formal reasoning. `self-generated` `self-training`<br>
  <sub>Chenyu Zhou et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.09709) · [pdf](https://arxiv.org/pdf/2607.09709)</sub>
- **ReNIO: Reweighting Negative Trajectory Importance for LLM On-Policy Distillation** — ReNIO explicitly develops and evaluates its trajectory weighting for both OPD and same-model OPSD. `privileged-context` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.23104) · [pdf](https://arxiv.org/pdf/2606.23104)</sub>
- **Learning from the Self-future: On-policy Self-distillation for dLLMs** — Uses privileged same-model view with RL plus dense distillation for diffusion language model. `privileged-context` `logit-KL`<br>
  <sub>Yifu Luo et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.18195) · [pdf](https://arxiv.org/pdf/2606.18195) · [code](https://github.com/xingzhejun/d-OPSD) · [code](https://github.com/xingzhejun/d-opsd-code)</sub>
- **Be My Tutor: On-Policy Co-Distillation for Mutual LLM Improvement via Peer Feedback** — Each LLM's teacher view uses its own correct rollout plus peer feedback, so the dense target is still produced by the same policy under privileged context. `self-copy` `self-distill`<br>
  <sub>Woohyeon Byeon et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.14368) · [pdf](https://arxiv.org/pdf/2606.14368)</sub>
- **When Context Returns: Toward Robust Internalization in On-Policy Distillation** — Uses privileged same-model view with representation matching for reasoning or general LLM. `privileged-context` `representation`<br>
  <sub>Xun Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.11627) · [pdf](https://arxiv.org/pdf/2606.11627)</sub>
- **Soft-NBCE: Entropy-Weighted Chunk Fusion for Long-Context** — Self-teaching with same model under privileged, feedback, or hindsight context, via token or logit distribution matching. `privileged-context` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.01101) · [pdf](https://arxiv.org/pdf/2606.01101)</sub>
- **RAFT: Data Refinement and Adaptive Distillation for Domain Fine-Tuning with Alleviated Forgetting** — Uses frozen or earlier copy with self-training or SFT for reasoning or general LLM. `frozen/earlier` `self-training`<br>
  <sub>Yuduo Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.00147) · [pdf](https://arxiv.org/pdf/2606.00147)</sub>
- **Distilling LLM Feedback for Lean Theorem Proving** — Uses privileged same-model view with RL plus dense distillation for code or formal reasoning. `privileged-context` `logit-KL`<br>
  <sub>Gaetan Narozniak et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.30861) · [pdf](https://arxiv.org/pdf/2605.30861)</sub>
- **Tailoring Teaching to Aptitude: Direction-Adaptive Self-Distillation for LLM Reasoning** — Uses privileged same-model view with RL plus dense distillation for reasoning or general LLM. `privileged-context` `logit-KL`<br>
  <sub>Hongbin Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.22263) · [pdf](https://arxiv.org/pdf/2605.22263)</sub>
- **Self-Policy Distillation via Capability-Selective Subspace Projection** — Explicit self-policy distillation from capability-selective self-generations. `frozen/earlier` `self-distill`<br>
  <sub>Guangya Hao et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.22675) · [pdf](https://arxiv.org/pdf/2605.22675)</sub>
- **OPPO: Bayesian Value Recursion for Token-Level Credit Assignment in LLM Reasoning** — Uses same-lineage or self-generated signal with RL plus dense distillation for code or formal reasoning. `self-generated` `self-distill`<br>
  <sub>Yu Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.21851) · [pdf](https://arxiv.org/pdf/2605.21851)</sub>
- **Self-Verified Distillation: Your Language Model Is Secretly Its Own Synthetic Data Pipeline** — Uses same-lineage or self-generated signal with self-training or SFT for reasoning or general LLM. `self-generated` `self-training`<br>
  <sub>Tony Lee et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.26132) · [pdf](https://arxiv.org/pdf/2605.26132)</sub>
- **AVSD: Adaptive-View Self-Distillation by Balancing Consensus and Teacher-Specific Privileged Signals** — Uses privileged same-model view with RL plus dense distillation for code or formal reasoning. `privileged-context` `self-distill`<br>
  <sub>Duy Nguyen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.20643) · [pdf](https://arxiv.org/pdf/2605.20643) · [code](https://github.com/duykhuongnguyen/AVSD)</sub>
- **Self-Supervised On-Policy Distillation for Reasoning Language Models** — Uses own outputs or same-policy view with RL plus dense distillation for code or formal reasoning. `frozen/earlier` `self-distill`<br>
  <sub>Zhiquan Tan et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.17497) · [pdf](https://arxiv.org/pdf/2605.17497)</sub>
- **MixSD: Mixed Contextual Self-Distillation for Knowledge Injection** — Uses same-lineage or self-generated signal with self-training or SFT for continual or knowledge. `self-copy` `self-training`<br>
  <sub>Jiarui Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.16865) · [pdf](https://arxiv.org/pdf/2605.16865)</sub>
- **Reducing the Safety Tax in LLM Safety Alignment with On-Policy Self-Distillation** — Uses privileged same-model view with token distribution matching for alignment or safety. `privileged-context` `representation`<br>
  <sub>Yu Fu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.15239) · [pdf](https://arxiv.org/pdf/2605.15239) · [code](https://github.com/FYYFU/OPSA)</sub>
- **Adaptive Teacher Exposure for Self-Distillation in LLM Reasoning** — Explicit adaptive exposure of a privileged self-teacher. `privileged-context` `self-distill`<br>
  <sub>Zihao Han et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.11458) · [pdf](https://arxiv.org/pdf/2605.11458)</sub>
- **EchoDistill:Alignment Noisy-to-Clean Self-Distillation for Robust Audio LLMs** — Self-teaching with same-model self copy, via token or logit distribution matching. `self-copy` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.23954) · [pdf](https://arxiv.org/pdf/2605.23954)</sub>
- **TAD: Temporal-Aware Trajectory Self-Distillation for Fast and Accurate Diffusion LLM** — Uses same-lineage or self-generated signal with token distribution matching for diffusion language model. `privileged-context` `logit-KL`<br>
  <sub>Haoyang Zhou et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.09536) · [pdf](https://arxiv.org/pdf/2605.09536) · [code](https://github.com/BHmingyang/TAD)</sub>
- **Crosslingual On-Policy Self-Distillation for Multilingual Reasoning** — Explicit cross-lingual on-policy self-distillation. `privileged-context` `logit-KL`<br>
  <sub>Yihong Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.09548) · [pdf](https://arxiv.org/pdf/2605.09548) · [code](https://github.com/cisnlp/COPSD)</sub>
- **Training with Harnesses: On-Policy Harness Self-Distillation for Complex Reasoning** — Explicit harness-conditioned self-distillation. `self-copy` `self-distill`<br>
  <sub>Zhengyang Zhao et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.08741) · [pdf](https://arxiv.org/pdf/2605.08741) · [code](https://github.com/zzy1127/OPHSD-On-Policy-Harness-Self-Distillation)</sub>
- **OPSD Compresses What RLVR Teaches: A Post-RL Compaction Stage for Reasoning Models** — Explicit OPSD as post-RL compaction. `privileged-context` `RL`<br>
  <sub>Jaehoon Kim et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.06188) · [pdf](https://arxiv.org/pdf/2605.06188)</sub>
- **Power Distribution Bridges Sampling, Self-Reward RL, and Self-Distillation** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.04542) · [pdf](https://arxiv.org/pdf/2605.04542)</sub>
- **PAINT: Partial-Solution Adaptive Interpolated Training for Self-Distilled Reasoners** — Explicit self-distillation with adaptive partial-solution guidance. `privileged-context` `self-training`<br>
  <sub>Zhiquan Tan et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.26573) · [pdf](https://arxiv.org/pdf/2604.26573) · [code](https://github.com/tzq1999/PAINT)</sub>
- **The Illusion of Certainty: Decoupling Capability and Calibration in On-Policy Distillation** — Uses privileged same-model view with sequence or behavior matching for code or formal reasoning. `privileged-context` `self-training`<br>
  <sub>Jiaxin Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.16830) · [pdf](https://arxiv.org/pdf/2604.16830) · [code](https://github.com/SalesforceAIResearch/CaOPD)</sub>
- **Shuffle the Context: RoPE-Perturbed Self-Distillation for Long-Context Adaptation** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `self-copy` `self-distill`<br>
  <sub>ICML 2026 · [abs](https://arxiv.org/abs/2604.14339) · [pdf](https://arxiv.org/pdf/2604.14339) · [ICML](https://icml.cc/virtual/2026/papers.html?filter=titles)</sub>
- **Embarrassingly Simple Self-Distillation Improves Code Generation** — Explicit verifier-free LLM self-distillation on raw model outputs. `frozen/earlier` `logit-KL`<br>
  <sub>Ruixiang Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.01193) · [pdf](https://arxiv.org/pdf/2604.01193) · [code](https://github.com/apple/ml-ssd)</sub>
- **HDPO: Hybrid Distillation Policy Optimization via Privileged Self-Distillation** — Explicit privileged self-distillation hybridized with RL. `privileged-context` `RL`<br>
  <sub>Ken Ding · arXiv 2026 · [abs](https://arxiv.org/abs/2603.23871) · [pdf](https://arxiv.org/pdf/2603.23871)</sub>
- **Bridging the Know-Act Gap via Task-Level Autoregressive Reasoning** — Self-teaching with same model under privileged, feedback, or hindsight context, via token or logit distribution matching. `privileged-context` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.22619) · [pdf](https://arxiv.org/pdf/2603.22619)</sub>
- **Offline Exploration-Aware Fine-Tuning for Long-Chain Mathematical Reasoning** — Self-teaching with same-model self copy, via sequence imitation or self-training. `self-copy` `self-training`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.16206) · [pdf](https://arxiv.org/pdf/2603.16206)</sub>
- **PACED: Distillation and On-Policy Self-Distillation at the Frontier of Student Competence** — Contains on-policy self-distillation scheduled at the frontier of student competence. `self-copy` `self-distill`<br>
  <sub>Yuanda Xu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.11178) · [pdf](https://arxiv.org/pdf/2603.11178) · [code](https://github.com/HJSang/OPSD_OnPolicyDistillation)</sub>
- **LinearARD: Linear-Memory Attention Distillation for RoPE Restoration** — Self-teaching with frozen or historical copy of the same model, via token or logit distribution matching. `frozen/earlier` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.00004) · [pdf](https://arxiv.org/pdf/2604.00004)</sub>
- **CRISP: Compressed Reasoning via Iterative Self-Policy Distillation** — Explicit iterative self-policy distillation for reasoning compression. `privileged-context` `logit-KL`<br>
  <sub>Hejian Sang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.05433) · [pdf](https://arxiv.org/pdf/2603.05433) · [code](https://github.com/HJSang/CRISP_Reasoning_Compression) · [code](https://github.com/HJSang/OPSD_Reasoning_Compression)</sub>
- **LaSER: Internalizing Explicit Reasoning into Latent Space for Dense Retrieval** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via representation or feature matching. `internal-view` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.01425) · [pdf](https://arxiv.org/pdf/2603.01425)</sub>
- **Learning from Partial Chain-of-Thought via Truncated-Reasoning Self-Distillation** — Uses same-lineage or self-generated signal with sequence or behavior matching for efficiency or compression. `frozen/earlier` `self-distill`<br>
  <sub>Gianluigi Silvestri et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.13274) · [pdf](https://arxiv.org/pdf/2603.13274)</sub>
- **GATES: Self-Distillation under Privileged Context with Consensus Gating** — One model is document-conditioned tutor and document-free student, with consensus-gated trajectory distillation. `privileged-context` `self-distill`<br>
  <sub>Alex Stein et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2602.20574) · [pdf](https://arxiv.org/pdf/2602.20574)</sub>
- **On-Policy Context Distillation for Language Models** — On-policy context distillation includes same-model experiential and prompt internalization. `internal-view` `logit-KL`<br>
  <sub>Tianzhu Ye et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2602.12275) · [pdf](https://arxiv.org/pdf/2602.12275) · [code](https://github.com/microsoft/LMOps/tree/main/opcd) · [code](https://github.com/microsoft/LMOps) · [code](https://github.com/ZijunSong/On-Policy-Context-Distillation)</sub>
- **Learning beyond Teacher: Generalized On-Policy Distillation with Reward Extrapolation** — Uses own outputs or same-policy view with RL plus dense distillation for code or formal reasoning. `self-copy` `self-distill`<br>
  <sub>Wenkai Yang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2602.12125) · [pdf](https://arxiv.org/pdf/2602.12125) · [code](https://github.com/RUCBM/G-OPD)</sub>
- **Few-Step Diffusion Language Models via Trajectory Self-Distillation** — Uses same-lineage or self-generated signal with token distribution matching for diffusion language model. `self-copy` `trajectory`<br>
  <sub>Tunyu Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2602.12262) · [pdf](https://arxiv.org/pdf/2602.12262) · [code](https://github.com/Tyrion58/T3D)</sub>
- **VocalNet-MDM: Accelerating Streaming Speech LLM via Self-Distilled Masked Diffusion Modeling** — Self-teaching with same-model self copy, via trajectory or consistency matching. `self-copy` `trajectory`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.08607) · [pdf](https://arxiv.org/pdf/2602.08607)</sub>
- **Multi-Token Prediction via Self-Distillation** — Online self-distillation converts one-token prediction into standalone multi-token prediction. `internal-view` `self-distill`<br>
  <sub>John Kirchenbauer et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2602.06019) · [pdf](https://arxiv.org/pdf/2602.06019) · [code](https://github.com/jwkirchenbauer/mtp-lm)</sub>
- **Internalizing LLM Reasoning via Discovery and Replay of Latent Actions** — Self-teaching with same model's generated data or an earlier checkpoint, via representation or feature matching. `frozen/earlier` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.04925) · [pdf](https://arxiv.org/pdf/2602.04925)</sub>
- **Making Expert Reasoning Learnable with Self-Distillation** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.02405) · [pdf](https://arxiv.org/pdf/2602.02405)</sub>
- **Expanding the Capabilities of Reinforcement Learning via Text Feedback** — RLTF-SD distills the policy own feedback-conditioned second turn into its single-turn policy. `self-copy` `RL`<br>
  <sub>Yuda Song et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2602.02482) · [pdf](https://arxiv.org/pdf/2602.02482)</sub>
- **ORBIT: On-policy Exploration-Exploitation for Controllable Multi-Budget Reasoning** — Uses same-lineage or self-generated signal with RL plus dense distillation for reasoning or general LLM. `self-generated` `self-distill`<br>
  <sub>Kun Liang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2601.08310) · [pdf](https://arxiv.org/pdf/2601.08310)</sub>
- **Semantic Soft Bootstrapping: Long Context Reasoning in LLMs without Reinforcement Learning** — The same LLM is teacher and student under different correctness contexts. `self-copy` `RL`<br>
  <sub>Purbesh Mitra et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2512.05105) · [pdf](https://arxiv.org/pdf/2512.05105) · [code](https://github.com/purbeshmitra/semantic-soft-bootstrapping)</sub>
- **SkillFactory: Self-Distillation For Learning Cognitive Behaviors** — Distills behavior elicited from a model under skill-specific prompting into the same base policy. Privileged prompting, behavior distillation. `self-copy` `self-training`<br>
  <sub>Zayne Sprague et al. · ICLR 2026 · [abs](https://arxiv.org/abs/2512.04072) · [pdf](https://arxiv.org/pdf/2512.04072) · [ICLR](https://iclr.cc/virtual/2026/poster/10006943) · [code](https://github.com/Zayne-sprague/SkillFactory)</sub>
- **Language Confusion Gate: Language-Aware Decoding Through Model Self-Distillation** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2510.17555) · [pdf](https://arxiv.org/pdf/2510.17555)</sub>
- **Artificial Hippocampus Networks for Efficient Long-Context Modeling** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2510.07318) · [pdf](https://arxiv.org/pdf/2510.07318)</sub>
- **KaVa: Latent Reasoning via Compressed KV-Cache Distillation** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via representation or feature matching. `internal-view` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2510.02312) · [pdf](https://arxiv.org/pdf/2510.02312)</sub>
- **IA2: Alignment with ICL Activations Improves Supervised Fine-Tuning** — The same model under in-context demonstrations supplies internal activation targets for the SFT model. Privileged ICL context, hidden-state matching. OpenReview source verified, local mirror unresolved at cutoff. `self-copy` `self-training`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2509.22621) · [pdf](https://arxiv.org/pdf/2509.22621) · [OpenReview](https://openreview.net/forum?id=r99m9ziONQ)</sub>
- **FastMTP: Accelerating LLM Inference with Enhanced Multi-Token Prediction** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via sequence imitation or self-training. `internal-view` `self-training`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2509.18362) · [pdf](https://arxiv.org/pdf/2509.18362)</sub>
- **SCoder: Iterative Self-Distillation for Bootstrapping Small-Scale Data Synthesizers to Empower Code LLMs** — Uses same-lineage or self-generated signal with self-training or SFT for code or formal reasoning. `self-copy` `self-training`<br>
  <sub>Xinyu Zhang et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2509.07858) · [pdf](https://arxiv.org/pdf/2509.07858)</sub>
- **Vocabulary Expansion of Large Language Models via Kullback-Leibler-Based Self-Distillation** — Uses same-lineage or self-generated signal with representation matching for code or formal reasoning. `self-copy` `representation`<br>
  <sub>Max Rehman Linder · arXiv 2025 · [abs](https://arxiv.org/abs/2508.15807) · [pdf](https://arxiv.org/pdf/2508.15807)</sub>
- **R-Zero: Self-Evolving Reasoning LLM from Zero Data** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2508.05004) · [pdf](https://arxiv.org/pdf/2508.05004) · [ICLR](https://iclr.cc/virtual/2026/papers.html?filter=titles)</sub>
- **SpeLLM: Character-Level Multi-Head Decoding** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2507.16323) · [pdf](https://arxiv.org/pdf/2507.16323)</sub>
- **DART: Distilling Autoregressive Reasoning to Silent Thought** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2506.11752) · [pdf](https://arxiv.org/pdf/2506.11752)</sub>
- **SeerAttention-R: Sparse Attention Adaptation for Long Reasoning** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2506.08889) · [pdf](https://arxiv.org/pdf/2506.08889)</sub>
- **Consistent Paths Lead to Truth: Self-Rewarding Reinforcement Learning for LLM Reasoning** — Cross-rollout consistency yields the model's own reward for reasoning RL. `self-generated` `RL`<br>
  <sub>NeurIPS 2025 · [abs](https://arxiv.org/abs/2506.08745) · [pdf](https://arxiv.org/pdf/2506.08745) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/565f995643da6329cec701f26f8579f5-Abstract-Conference.html)</sub>
- **Absolute Zero: Reinforced Self-play Reasoning with Zero Data** — A single LM proposes problems and solves them, with executable verification providing reward. `frozen/earlier` `self-distill`<br>
  <sub>NeurIPS 2025 · [abs](https://arxiv.org/abs/2505.03335) · [pdf](https://arxiv.org/pdf/2505.03335) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/9837dc00ff67d176373268ed48042d49-Abstract-Conference.html)</sub>
- **Learning to Plan Before Answering: Self-Teaching LLMs to Learn Abstract Plans for Problem Solving** — The LM derives abstract plans from its own successful reasoning and trains itself to plan first. Self-generated latent plan, reasoning. `privileged-context` `self-training`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2505.00031) · [pdf](https://arxiv.org/pdf/2505.00031) · [ICLR](https://iclr.cc/virtual/2025/poster/30031)</sub>
- **SPC: Evolving Self-Play Critic via Adversarial Games for LLM Reasoning** — The policy and critic co-evolve through adversarial self-play. `frozen/earlier` `self-distill`<br>
  <sub>NeurIPS 2025 · [abs](https://arxiv.org/abs/2504.19162) · [pdf](https://arxiv.org/pdf/2504.19162) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/cb7baa005c239c1c7c4098c2a9e00450-Abstract-Conference.html)</sub>
- **Universal Cross-Tokenizer Distillation via Approximate Likelihood Matching** — One verified use case transfers the same LLM across tokenizers and is explicitly treated as self-distillation. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2503.20083) · [pdf](https://arxiv.org/pdf/2503.20083)</sub>
- **CODI: Compressing Chain-of-Thought into Continuous Space via Self-Distillation** — The model's explicit chain of thought teaches its own continuous latent reasoning path. `internal-view` `representation`<br>
  <sub>Zhenyi Shen et al. · EMNLP 2025 · [abs](https://arxiv.org/abs/2502.21074) · [pdf](https://arxiv.org/pdf/2502.21074) · [EMNLP](https://aclanthology.org/2025.emnlp-main.36/) · [code](https://github.com/zhenyi4/codi)</sub>
- **Training Language Models to Self-Correct via Reinforcement Learning** — SCoRe uses multi-turn on-policy RL so the model learns to improve its own first answer. Self-correction, two-stage RL, reasoning. `self-generated` `RL`<br>
  <sub>ICLR 2025 · [ICLR](https://iclr.cc/virtual/2025/poster/30501)</sub>
- **Genius: A Generalizable and Purely Unsupervised Self-Training Framework For Advanced Reasoning** — Self-generated reasoning and unsupervised selection form the training set. `self-generated` `self-training`<br>
  <sub>ACL 2025 · [ACL](https://aclanthology.org/2025.acl-long.644/)</sub>
- **Self-Improvement in Language Models: The Sharpening Mechanism** — Formalizes self-verification followed by SFT or RLHF as distribution sharpening and states coverage conditions. Theory and limits, central explanatory paper. `self-generated` `logit-KL`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2412.01951) · [pdf](https://arxiv.org/pdf/2412.01951) · [OpenReview](https://openreview.net/forum?id=WJaUkwci9o)</sub>
- **B-STaR: Monitoring and Balancing Exploration and Exploitation in Self-Taught Reasoners** — Balances correct self-generated reasoning data against exploration across rounds. Own solutions, STaR branch, pass-rate balance precursor. `self-generated` `self-distill`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2412.17256) · [pdf](https://arxiv.org/pdf/2412.17256) · [ICLR](https://iclr.cc/virtual/2025/poster/29776)</sub>
- **Self-Training Meets Consistency: Improving LLMs' Reasoning with Consistency-Driven Rationale Evaluation** — The model's cross-sample consistency filters its own rationales for fine-tuning. `self-generated` `self-training`<br>
  <sub>NAACL 2025 · [abs](https://arxiv.org/abs/2411.06387) · [pdf](https://arxiv.org/pdf/2411.06387) · [NAACL](https://aclanthology.org/2025.naacl-long.528/)</sub>
- **Beyond Autoregression: Fast LLMs via Self-Distillation Through Time** — Later autoregressive states teach earlier parallel predictions within the same LLM. Internal temporal teacher, acceleration. `self-copy` `trajectory`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2410.21035) · [pdf](https://arxiv.org/pdf/2410.21035) · [ICLR](https://iclr.cc/virtual/2025/poster/27972)</sub>
- **ReGenesis: LLMs can Grow into Reasoning Generalists via Self-Improvement** — The model generates, verifies, and trains on its own reasoning data across tasks. Own solutions, verifier filtering, general reasoning. `self-generated` `self-distill`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2410.02108) · [pdf](https://arxiv.org/pdf/2410.02108) · [ICLR](https://iclr.cc/virtual/2025/poster/29261)</sub>
- **Self-Distillation for Model Stacking Unlocks Cross-Lingual NLU in 200+ Languages** — Uses same-lineage or self-generated signal with representation matching for alignment or safety. `self-copy` `representation`<br>
  <sub>Fabian David Schmidt et al. · arXiv 2024 · [abs](https://arxiv.org/abs/2406.12739) · [pdf](https://arxiv.org/pdf/2406.12739)</sub>
- **Self-Tuning: Instructing LLMs to Effectively Acquire New Knowledge through Self-Teaching** — Uses self-revision or hindsight view with sequence or behavior matching for efficiency or compression. `privileged-context` `self-distill`<br>
  <sub>Xiaoying Zhang et al. · arXiv 2024 · [abs](https://arxiv.org/abs/2406.06326) · [pdf](https://arxiv.org/pdf/2406.06326) · [code](https://github.com/zhangxy-2019/Effective-Knowledge-Injection)</sub>
- **Speculative Decoding via Early-exiting for Faster LLM Inference with Thompson Sampling Control Mechanism** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via paper-specific self-distillation objective. `internal-view` `self-distill`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2406.03853) · [pdf](https://arxiv.org/pdf/2406.03853)</sub>
- **ReflectionCoder: Learning from Reflection Sequence for Enhanced One-off Code Generation** — Self-teaching with same model under privileged, feedback, or hindsight context, via paper-specific self-distillation objective. `privileged-context` `self-distill`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2405.17057) · [pdf](https://arxiv.org/pdf/2405.17057)</sub>
- **Medusa: Simple LLM Inference Acceleration Framework with Multiple Decoding Heads** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via representation or feature matching. `internal-view` `representation`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2401.10774) · [pdf](https://arxiv.org/pdf/2401.10774)</sub>
- **Self-Training with Direct Preference Optimization Improves Chain-of-Thought Reasoning** — Correct and incorrect self-generated chains form DPO pairs for the next checkpoint. `self-generated` `preference`<br>
  <sub>ACL 2024 · [ACL](https://aclanthology.org/2024.acl-long.643/)</sub>
- **What Makes it Ok to Set a Fire? Iterative Self-distillation of Contexts and Rationales for Disambiguating Defeasible Social and Moral Situations** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2310.15431) · [pdf](https://arxiv.org/pdf/2310.15431)</sub>
- **MoT: Memory-of-Thought Enables ChatGPT to Self-Improve** — Same model builds a persistent memory of its own solved reasoning traces for later inference. `self-generated` `self-training`<br>
  <sub>EMNLP 2023 · [abs](https://arxiv.org/abs/2305.05181) · [pdf](https://arxiv.org/pdf/2305.05181) · [EMNLP](https://aclanthology.org/2023.emnlp-main.392/)</sub>
- **Learning Math Reasoning from Self-Sampled Correct and Partially-Correct Solutions** — The language model learns from its own sampled solutions after correctness and partial-credit filtering. Early own-solution predecessor to ReST-MCTS, B-STaR, and RLVR self-distillation. `self-generated` `RL`<br>
  <sub>ICLR 2023 · [abs](https://arxiv.org/abs/2205.14318) · [pdf](https://arxiv.org/pdf/2205.14318) · [OpenReview](https://openreview.net/forum?id=4D4TSJE6-K)</sub>

### Agents, Tools & Interaction

<sub>84 papers</sub>

- **⭐ Learning from Own Solutions: Self-Conditioned Credit Assignment for Reinforcement Learning with Verifiable Rewards** — Uses privileged same-model view with RL plus dense distillation for agentic or interactive. `privileged-context` `RL`<br>
  <sub>Yingyu Shan et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.18810) · [pdf](https://arxiv.org/pdf/2606.18810)</sub>
- **⭐ Localizing Credit at the Divergence: Path-Conditioned Self-Distillation for LLM Reasoning** — Uses self-revision or hindsight view with RL plus dense distillation for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Yu Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.15576) · [pdf](https://arxiv.org/pdf/2606.15576)</sub>
- **⭐ PBSD: Privileged Bayesian Self-Distillation for Long-Horizon Credit Assignment** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Yang Tian et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.09348) · [pdf](https://arxiv.org/pdf/2606.09348)</sub>
- **⭐ Restoring the Sweet Spot: Pass-Rate Weighted Self-Distillation for LLM Reasoning** — Uses privileged same-model view with RL plus dense distillation for agentic or interactive. `self-copy` `logit-KL`<br>
  <sub>Zehao Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.27765) · [pdf](https://arxiv.org/pdf/2605.27765)</sub>
- **⭐ AMR-SD: Asymmetric Meta-Reflective Self-Distillation for Token-Level Credit Assignment** — Uses self-revision or hindsight view with RL plus dense distillation for agentic or interactive. `privileged-context` `logit-KL`<br>
  <sub>Zhenlin Wei et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.18529) · [pdf](https://arxiv.org/pdf/2605.18529)</sub>
- **⭐ Self-Distilled Agentic Reinforcement Learning** — Uses self-revision or hindsight view with RL plus dense distillation for multimodal or VLM. `privileged-context` `RL`<br>
  <sub>Zhengxi Lu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.15155) · [pdf](https://arxiv.org/pdf/2605.15155) · [code](https://github.com/ZJU-REAL/SDAR)</sub>
- **⭐ Respecting Self-Uncertainty in On-Policy Self-Distillation for Efficient LLM Reasoning** — Uses privileged same-model view with sequence or behavior matching for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Junlong Ke et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.13255) · [pdf](https://arxiv.org/pdf/2605.13255)</sub>
- **⭐ OGLS-SD: On-Policy Self-Distillation with Outcome-Guided Logit Steering for LLM Reasoning** — Uses self-revision or hindsight view with token distribution matching for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Yuxiao Yang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.12400) · [pdf](https://arxiv.org/pdf/2605.12400)</sub>
- **⭐ GEAR: Granularity-Adaptive Advantage Reweighting for LLM Agents via Self-Distillation** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `self-copy` `logit-KL`<br>
  <sub>Sijia Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.11853) · [pdf](https://arxiv.org/pdf/2605.11853)</sub>
- **⭐ TRACE: Distilling Where It Matters via Token-Routed Self On-Policy Alignment** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Jiaxuan Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.10194) · [pdf](https://arxiv.org/pdf/2605.10194)</sub>
- **⭐ Rebellious Student: Reversing Teacher Signals for Reasoning Exploration with Self-Distilled RLVR** — Uses own outputs or same-policy view with RL plus dense distillation for multimodal or VLM. `privileged-context` `RL`<br>
  <sub>Jeonghye Kim et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.10781) · [pdf](https://arxiv.org/pdf/2605.10781)</sub>
- **⭐ Preference-Based Self-Distillation: Beyond KL Matching via Reward Regularization** — Uses own outputs or same-policy view with preference or ranking for agentic or interactive. `privileged-context` `preference`<br>
  <sub>Xin Yu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.05040) · [pdf](https://arxiv.org/pdf/2605.05040)</sub>
- **⭐ Self-Distilled Reinforcement Learning for Co-Evolving Agentic Recommender Systems** — Uses same-lineage or self-generated signal with preference or ranking for agentic or interactive. `frozen/earlier` `RL`<br>
  <sub>Zongwei Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.10029) · [pdf](https://arxiv.org/pdf/2604.10029)</sub>
- **⭐ Unifying Group-Relative and Self-Distillation Policy Optimization via Sample Routing** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `self-copy` `RL`<br>
  <sub>Gengsheng Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.02288) · [pdf](https://arxiv.org/pdf/2604.02288)</sub>
- **⭐ Reinforcement Learning via Self-Distillation** — The current policy is conditioned on textual environment feedback and serves as the token-level teacher for its unconditioned self. This is the supplied SDPO baseline. `privileged-context` `RL`<br>
  <sub>Jonas Hübotter et al. · ICML 2026 · [abs](https://arxiv.org/abs/2601.20802) · [pdf](https://arxiv.org/pdf/2601.20802) · [ICML](https://icml.cc/virtual/2026/poster/64121) · [code](https://github.com/lasgroup/SDPO)</sub>
- **SEED: Self-Evolving On-Policy Distillation for Agentic Reinforcement Learning** — Uses self-revision or hindsight view with RL plus dense distillation for multimodal or VLM. `privileged-context` `RL`<br>
  <sub>Jinyang Wu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.14777) · [pdf](https://arxiv.org/pdf/2607.14777) · [code](https://github.com/jinyangwu/SEED)</sub>
- **DeepSearch-World: Self-Distillation for Deep Search Agents in a Verifiable Environment** — Uses self-revision or hindsight view with RL plus dense distillation for agentic or interactive. `privileged-context` `self-distill`<br>
  <sub>Xinyu Geng et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.07820) · [pdf](https://arxiv.org/pdf/2607.07820)</sub>
- **Neuron-Aware Data Selection for Annotation-Free LLM Self-Distillation** — Uses own outputs or same-policy view with RL plus dense distillation for multimodal or VLM. `frozen/earlier` `self-distill`<br>
  <sub>Zhuowei Chen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.02460) · [pdf](https://arxiv.org/pdf/2607.02460)</sub>
- **DemoPSD: Disagreement-Modulated Policy Self-Distillation** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Yunhe Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.02502) · [pdf](https://arxiv.org/pdf/2607.02502)</sub>
- **KbSD: Knowledge Boundary aware Self-Distillation for Behavioral Calibration in Agentic Search** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Tao Feng et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.29863) · [pdf](https://arxiv.org/pdf/2606.29863)</sub>
- **DRIFT: Difficulty Routing Self-DIstillation with Rhythm-Gated Exploration and Success BuFfer Training** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `frozen/earlier` `self-distill`<br>
  <sub>Haisen Luo et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.30345) · [pdf](https://arxiv.org/pdf/2606.30345)</sub>
- **PHF: Privileged Hidden Flow for On-Policy Self-Distillation** — Uses privileged same-model view with representation matching for multimodal or VLM. `privileged-context` `representation`<br>
  <sub>Yuhan Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.29340) · [pdf](https://arxiv.org/pdf/2606.29340)</sub>
- **CRAFT: Counterfactual Credit Assignment from Free Sibling Rollouts for Self-Distilled Agentic Reinforcement Learning** — Uses EMA or momentum copy with RL plus dense distillation for agentic or interactive. `EMA-teacher` `self-distill`<br>
  <sub>Zibin Meng et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.29476) · [pdf](https://arxiv.org/pdf/2606.29476)</sub>
- **OPID: On-Policy Skill Distillation for Agentic Reinforcement Learning** — Uses frozen or earlier copy with RL plus dense distillation for multimodal or VLM. `privileged-context` `RL`<br>
  <sub>Shuo Yang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.26790) · [pdf](https://arxiv.org/pdf/2606.26790) · [code](https://github.com/jinyangwu/OPID)</sub>
- **PolicyAlign: Direct Policy-Based Safety Alignment for Large Language Models** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.25442) · [pdf](https://arxiv.org/pdf/2606.25442)</sub>
- **Rethinking Reward Supervision: Rubric-Conditioned Self-Distillation** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Siyi Gu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.19327) · [pdf](https://arxiv.org/pdf/2606.19327) · [code](https://github.com/carriegu0818/RCSD)</sub>
- **Learning from Your Own Mistakes: Constructing Learnable Micro-Reflective Trajectories for Self-Distillation** — Uses self-revision or hindsight view with RL plus dense distillation for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Zhilin Huang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.18844) · [pdf](https://arxiv.org/pdf/2606.18844)</sub>
- **OPD-Evolver: Cultivating Holistic Agent Evolver via On-Policy Distillation** — Uses self-revision or hindsight view with sequence or behavior matching for agentic or interactive. `privileged-context` `self-distill`<br>
  <sub>Guibin Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.17628) · [pdf](https://arxiv.org/pdf/2606.17628) · [code](https://github.com/bingreeky/opd-evolver)</sub>
- **Rubric-Guided Self-Distillation: Post-Training Without Rubric Verifiers** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>MohammadHossein Rezaei et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.12507) · [pdf](https://arxiv.org/pdf/2606.12507)</sub>
- **Keep Policy Gradient in Charge: Sibling-Guided Credit Distillation for Long-Horizon Tool-Use Agents** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `self-copy` `RL`<br>
  <sub>Tianyu Ding et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.12634) · [pdf](https://arxiv.org/pdf/2606.12634)</sub>
- **HERO: Hindsight-Enhanced Reflection from Environment Observations for Agentic Self-Distillation** — Uses self-revision or hindsight view with RL plus dense distillation for agentic or interactive. `privileged-context` `logit-KL`<br>
  <sub>Haoran Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.11559) · [pdf](https://arxiv.org/pdf/2606.11559)</sub>
- **ParaBridge: Bridging Paralinguistic Perception and Dialogue Behavior in Speech Language Models** — Uses privileged same-model view with sequence or behavior matching for multimodal or VLM. `privileged-context` `representation`<br>
  <sub>Yuxiang Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.10581) · [pdf](https://arxiv.org/pdf/2606.10581)</sub>
- **Trajectory-Refined Distillation** — TRD is explicitly evaluated with a same-model privileged OPSD teacher, not only with an external OPD teacher. `privileged-context` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.08432) · [pdf](https://arxiv.org/pdf/2606.08432)</sub>
- **Physics-Guided Policy Optimization with Self-Distillation** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `RL`<br>
  <sub>Ke Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.03620) · [pdf](https://arxiv.org/pdf/2606.03620)</sub>
- **Constitutional On-Policy Safe Distillation** — Uses privileged same-model view with token distribution matching for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Ming Wen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.03089) · [pdf](https://arxiv.org/pdf/2606.03089)</sub>
- **COMAP: Co-Evolving World Models and Agent Policies for LLM Agents** — Uses self-revision or hindsight view with sequence or behavior matching for agentic or interactive. `privileged-context` `self-training`<br>
  <sub>Youwei Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.02372) · [pdf](https://arxiv.org/pdf/2606.02372)</sub>
- **Same Evidence, Different Answers: Canonical-Context On-Policy Distillation for Multi-Turn Language Models** — Uses privileged same-model view with sequence or behavior matching for agentic or interactive. `privileged-context` `self-training`<br>
  <sub>Zizhuo Lin et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.30251) · [pdf](https://arxiv.org/pdf/2605.30251)</sub>
- **GDSD: Reinforcement Learning as Guided Denoiser Self-Distillation for Diffusion Language Models** — Uses same-lineage or self-generated signal with RL plus dense distillation for diffusion language model. `self-copy` `RL`<br>
  <sub>Xiaohang Tang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.29398) · [pdf](https://arxiv.org/pdf/2605.29398) · [code](https://github.com/GaryBall/GDSD)</sub>
- **ROSD: Reflective On-Policy Self-Distillation for Language Model Reasoning across Domains** — Uses self-revision or hindsight view with sequence or behavior matching for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Ziqi Zhao et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.28014) · [pdf](https://arxiv.org/pdf/2605.28014) · [code](https://github.com/ZiqiZhao1/ROSD)</sub>
- **StepOPSD: Step-Aware Online Preference Distillation for Agent Reinforcement Learning** — Uses self-revision or hindsight view with preference or ranking for agentic or interactive. `privileged-context` `preference`<br>
  <sub>Yanfei Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.27140) · [pdf](https://arxiv.org/pdf/2605.27140)</sub>
- **MAIGO: Mitigating Lost-in-Conversation with History-Cleaned On-Policy Self-Distillation** — Uses privileged same-model view with sequence or behavior matching for agentic or interactive. `self-copy` `self-distill`<br>
  <sub>Haoyu Zheng et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.27186) · [pdf](https://arxiv.org/pdf/2605.27186)</sub>
- **EDGE-OPD: Internalizing Privileged Context with Evidence Guided On-Policy Distillation** — Uses privileged same-model view with preference or ranking for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Aristotelis Lazaridis et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.23493) · [pdf](https://arxiv.org/pdf/2605.23493)</sub>
- **Unlocking Proactivity in Task-Oriented Dialogue** — Uses privileged same-model view with RL plus dense distillation for agentic or interactive. `privileged-context` `representation`<br>
  <sub>Azure Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.22240) · [pdf](https://arxiv.org/pdf/2605.22240)</sub>
- **Search-E1: Self-Distillation Drives Self-Evolution in Search-Augmented Reasoning** — Uses privileged same-model view with RL plus dense distillation for agentic or interactive. `privileged-context` `logit-KL`<br>
  <sub>Zihan Liang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.22511) · [pdf](https://arxiv.org/pdf/2605.22511)</sub>
- **What and When to Distill: Selective Hindsight Distillation for Multi-Turn Agents** — Uses self-revision or hindsight view with RL plus dense distillation for agentic or interactive. `privileged-context` `self-distill`<br>
  <sub>Xiaozhe Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.19447) · [pdf](https://arxiv.org/pdf/2605.19447) · [code](https://github.com/OliverLeeXZ/SERL)</sub>
- **SD-Search: On-Policy Hindsight Self-Distillation for Search-Augmented Reasoning** — Uses self-revision or hindsight view with RL plus dense distillation for agentic or interactive. `privileged-context` `self-distill`<br>
  <sub>Yufei Ma et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.18299) · [pdf](https://arxiv.org/pdf/2605.18299)</sub>
- **It Takes Two: Complementary Self-Distillation for Contextual Integrity in LLMs** — Uses same-lineage or self-generated signal with RL plus dense distillation for agentic or interactive. `self-copy` `logit-KL`<br>
  <sub>Sangwoo Park et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.20258) · [pdf](https://arxiv.org/pdf/2605.20258) · [code](https://github.com/sw-programmer/SelfCI)</sub>
- **HINT-SD: Targeted Hindsight Self-Distillation for Long-Horizon Agents** — Uses self-revision or hindsight view with RL plus dense distillation for agentic or interactive. `privileged-context` `self-distill`<br>
  <sub>Woongyeng Yeo et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.17873) · [pdf](https://arxiv.org/pdf/2605.17873)</sub>
- **STOP: Structured On-Policy Pruning of Long-Form Reasoning in Low-Data Regimes** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.13165) · [pdf](https://arxiv.org/pdf/2605.13165)</sub>
- **Self-Distilled Trajectory-Aware Boltzmann Modeling: Bridging the Training-Inference Discrepancy in Diffusion Language Models** — Explicit self-distilled trajectory training for diffusion language models. `self-copy` `preference`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.11854) · [pdf](https://arxiv.org/pdf/2605.11854)</sub>
- **From Generic Correlation to Input-Specific Credit in On-Policy Self Distillation** — Explicit on-policy self-distillation with input-specific credit. `self-copy` `logit-KL`<br>
  <sub>Guobin Shen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.11613) · [pdf](https://arxiv.org/pdf/2605.11613)</sub>
- **Unmasking On-Policy Distillation: Where It Helps, Where It Hurts, and Why** — This empirical paper directly diagnoses self-distillation contexts and token gradients, so it is part of the core evidence base. `self-copy` `self-distill`<br>
  <sub>Mohammadreza Armandpour et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.10889) · [pdf](https://arxiv.org/pdf/2605.10889)</sub>
- **ORACLE: Anticipating Scams from Partial Trajectories in Streaming App Usage** — Self-teaching with same model under privileged, feedback, or hindsight context, via representation or feature matching. `privileged-context` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.16363) · [pdf](https://arxiv.org/pdf/2605.16363)</sub>
- **Healthcare AI GYM for Medical Agents** — Uses EMA or momentum copy with RL plus dense distillation for agentic or interactive. `EMA-teacher` `self-distill`<br>
  <sub>Minbyul Jeong · arXiv 2026 · [abs](https://arxiv.org/abs/2605.02943) · [pdf](https://arxiv.org/pdf/2605.02943) · [code](https://github.com/minstar/Healthcare_GYM)</sub>
- **$π$-Play: Multi-Agent Self-Play via Privileged Self-Distillation without External Data** — Explicit privileged self-distillation in multi-agent self-play. `privileged-context` `self-distill`<br>
  <sub>Yaocheng Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.14054) · [pdf](https://arxiv.org/pdf/2604.14054) · [code](https://github.com/zhyaoch/pi-play)</sub>
- **Skill-SD: Skill-Conditioned Self-Distillation for Multi-turn LLM Agents** — Explicit skill-conditioned on-policy self-distillation for LLM agents. `privileged-context` `logit-KL`<br>
  <sub>Hao Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.10674) · [pdf](https://arxiv.org/pdf/2604.10674)</sub>
- **Expert Personas Improve LLM Alignment but Damage Accuracy: Bootstrapping Intent-Based Persona Routing with PRISM** — Self-teaching with same-model self copy, via sequence imitation or self-training. `self-copy` `self-training`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.18507) · [pdf](https://arxiv.org/pdf/2603.18507)</sub>
- **Retrospective In-Context Learning for Temporal Credit Assignment with Large Language Models** — The LLM policy compares its plain and hindsight-conditioned distributions to generate dense credit for self-improvement. `self-generated` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.17497) · [pdf](https://arxiv.org/pdf/2602.17497)</sub>
- **Aligning Language Models from User Interactions** — Uses self-revision or hindsight view with preference or ranking for agentic or interactive. `privileged-context` `preference`<br>
  <sub>Thomas Kleine Buening et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.12273) · [pdf](https://arxiv.org/pdf/2603.12273) · [code](https://github.com/lasgroup/user_interactions)</sub>
- **Internalizing Meta-Experience into Memory for Guided Reinforcement Learning in Large Language Models** — Self-teaching with same-model self copy, via reinforcement learning or reward-shaped update. `self-copy` `RL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.10224) · [pdf](https://arxiv.org/pdf/2602.10224)</sub>
- **Privileged Information Distillation for Language Models** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>Emiliano Penaloza et al. · ICML 2026 · [abs](https://arxiv.org/abs/2602.04942) · [pdf](https://arxiv.org/pdf/2602.04942) · [ICML](https://icml.cc/virtual/2026/papers.html?filter=titles) · [code](https://github.com/Emilianopp/Privileged-Information-Distillation)</sub>
- **Entropy-Preserving Supervised Fine-Tuning via Adaptive Self-Distillation for Large Reasoning Models** — Self-teaching with same model's generated data or an earlier checkpoint, via token or logit distribution matching. `frozen/earlier` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.02244) · [pdf](https://arxiv.org/pdf/2602.02244)</sub>
- **D-CORE: Incentivizing Task Decomposition in Large Reasoning Models for Complex Tool Use** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.02160) · [pdf](https://arxiv.org/pdf/2602.02160)</sub>
- **d-TreeRPO: Towards More Reliable Policy Optimization for Diffusion Language Models** — Self-teaching with same-model self copy, via reinforcement learning or reward-shaped update. `self-copy` `RL`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2512.09675) · [pdf](https://arxiv.org/pdf/2512.09675)</sub>
- **Native Parallel Reasoner: Reasoning in Parallelism via Self-Distilled Reinforcement Learning** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `self-copy` `RL`<br>
  <sub>Tong Wu et al. · ICML 2026 · [abs](https://arxiv.org/abs/2512.07461) · [pdf](https://arxiv.org/pdf/2512.07461) · [ICML](https://icml.cc/virtual/2026/papers.html?filter=titles) · [code](https://github.com/bigai-nlco/Native-Parallel-Reasoner)</sub>
- **EvolveR: Self-Evolving LLM Agents through an Experience-Driven Lifecycle** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `self-copy` `self-distill`<br>
  <sub>ICML 2026 · [abs](https://arxiv.org/abs/2510.16079) · [pdf](https://arxiv.org/pdf/2510.16079) · [OpenReview](https://openreview.net/forum?id=BamDfCP5R3)</sub>
- **Self-CriTeach: LLM Self-Teaching and Self-Critiquing for Improving Robotic Planning via Automated Domain Generation** — Uses same-lineage or self-generated signal with RL plus dense distillation for agentic or interactive. `self-generated` `self-distill`<br>
  <sub>Jinbang Huang et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2509.21543) · [pdf](https://arxiv.org/pdf/2509.21543)</sub>
- **Decoupling Understanding from Reasoning via Problem Space Mapping for Small-Scale Model Reasoning** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2508.10019) · [pdf](https://arxiv.org/pdf/2508.10019)</sub>
- **Improving Constrained Language Generation via Self-Distilled Twisted Sequential Monte Carlo** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2507.02315) · [pdf](https://arxiv.org/pdf/2507.02315)</sub>
- **SPIRAL: Self-Play on Zero-Sum Games Incentivizes Reasoning via Multi-Agent Multi-Turn Reinforcement Learning** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `RL`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2506.24119) · [pdf](https://arxiv.org/pdf/2506.24119) · [ICLR](https://iclr.cc/virtual/2026/poster/10011289)</sub>
- **SiriuS: Self-improving Multi-agent Systems via Bootstrapped Reasoning** — Agent copies bootstrap reasoning traces and update the shared system. `self-generated` `self-distill`<br>
  <sub>NeurIPS 2025 · [abs](https://arxiv.org/abs/2502.04780) · [pdf](https://arxiv.org/pdf/2502.04780) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/b45279ac82cb017a5f55ea7d3653193a-Abstract-Conference.html)</sub>
- **Token-Level Self-Play with Importance-Aware Guidance for Large Language Models** — Moves self-play learning from sequence pairs to selected important tokens. `frozen/earlier` `logit-KL`<br>
  <sub>NeurIPS 2025 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/aec7c15af9de0979b7c138e46d057c80-Abstract-Conference.html)</sub>
- **Mitigating Tail Narrowing in LLM Self-Improvement via Socratic-Guided Sampling** — Diagnoses diversity collapse and broadens the model's self-generated training distribution. `self-generated` `logit-KL`<br>
  <sub>NAACL 2025 · [NAACL](https://aclanthology.org/2025.naacl-long.533/)</sub>
- **Enhancing GUI Agent with Uncertainty-Aware Self-Trained Evaluator** — A GUI agent trains its own evaluator on interaction outcomes and uses it to improve trajectories. `self-generated` `self-distill`<br>
  <sub>NeurIPS 2025 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/d067d16e3e5fe8fa8a3e62909907659a-Abstract-Conference.html)</sub>
- **Dynamic Self-Distillation via Previous Mini-batches for Fine-tuning Small Language Models** — Self-teaching with EMA, momentum, or recent historical copy of the same model, via token or logit distribution matching. `EMA-teacher` `logit-KL`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2411.16991) · [pdf](https://arxiv.org/pdf/2411.16991)</sub>
- **WebRL: Training LLM Web Agents via Self-Evolving Online Curriculum Reinforcement Learning** — The agent's current policy and outcomes create an evolving curriculum and training trajectories. Earlier policy, environment reward, web agents. `self-generated` `RL`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2411.02337) · [pdf](https://arxiv.org/pdf/2411.02337) · [ICLR](https://iclr.cc/virtual/2025/poster/28354)</sub>
- **Differentially Private Learning Needs Better Model Initialization and Self-Distillation** — Self-teaching with same-model self copy, via sequence imitation or self-training. `self-copy` `self-training`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2410.17566) · [pdf](https://arxiv.org/pdf/2410.17566)</sub>
- **Recursive Introspection: Teaching Language Model Agents How to Self-Improve** — RISE trains a model on its own multi-turn failed and corrected trajectories with environment feedback. `self-generated` `self-distill`<br>
  <sub>NeurIPS 2024 · [abs](https://arxiv.org/abs/2407.18219) · [pdf](https://arxiv.org/pdf/2407.18219) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/639d992f819c2b40387d4d5170b8ffd7-Abstract-Conference.html)</sub>
- **Mitigating Language-Level Performance Disparity in mPLMs via Teacher Language Selection and Cross-lingual Self-Distillation** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2404.08491) · [pdf](https://arxiv.org/pdf/2404.08491)</sub>
- **Role Prompting Guided Domain Adaptation with General Capability Preserve for Large Language Models** — Self-teaching with same model's generated data or an earlier checkpoint, via sequence imitation or self-training. `frozen/earlier` `self-training`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2403.02756) · [pdf](https://arxiv.org/pdf/2403.02756)</sub>
- **Self-Distillation Bridges Distribution Gap in Language Model Fine-Tuning** — Same model under a stronger context teaches its weaker-context copy on the student's distribution. `self-copy` `self-distill`<br>
  <sub>Zhaorui Yang et al. · ACL 2024 · [abs](https://arxiv.org/abs/2402.13669) · [pdf](https://arxiv.org/pdf/2402.13669) · [ACL](https://aclanthology.org/2024.acl-long.58/) · [code](https://github.com/sail-sg/sdft)</sub>
- **CodeIt: Self-Improving Language Models with Prioritized Hindsight Replay** — A code LM generates programs, receives execution feedback, and reuses successful or corrected trajectories. Own solutions, environment feedback, agent/code branch. `privileged-context` `self-training`<br>
  <sub>ICML 2024 · [abs](https://arxiv.org/abs/2402.04858) · [pdf](https://arxiv.org/pdf/2402.04858) · [ICML](https://proceedings.mlr.press/v235/butt24a.html)</sub>
- **Self-Rewarding Language Models** — The LLM generates and judges its own responses to create iterative preference data. `self-generated` `preference`<br>
  <sub>Weizhe Yuan et al. · ICML 2024 · [abs](https://arxiv.org/abs/2401.10020) · [pdf](https://arxiv.org/pdf/2401.10020) · [ICML](https://proceedings.mlr.press/v235/yuan24d.html)</sub>
- **ReST-MCTS*: LLM Self-Training via Process Reward Guided Tree Search** — Tree search and a process reward select the model's own reasoning trajectories for iterative fine-tuning. `self-generated` `self-training`<br>
  <sub>NeurIPS 2024 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/76ec4dc30e9faaf0e4b6093eaa377218-Abstract-Conference.html)</sub>

### Vision-Language & Multimodal

<sub>108 papers</sub>

- **⭐ CAST: Non-Privileged Clipped Asymmetric Self-Teaching with Advantage Flipping for GRPO** — Uses privileged same-model view with preference or ranking for multimodal or VLM. `privileged-context` `RL`<br>
  <sub>Yang Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.00172) · [pdf](https://arxiv.org/pdf/2606.00172)</sub>
- **⭐ CEPO: RLVR Self-Distillation using Contrastive Evidence Policy Optimization** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `self-copy` `RL`<br>
  <sub>Ahmed Heakl et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.19436) · [pdf](https://arxiv.org/pdf/2605.19436) · [code](https://github.com/ahmedheakl/CEPO)</sub>
- **⭐ VISD: Enhancing Video Reasoning via Structured Self-Distillation** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `trajectory`<br>
  <sub>Hao Lin et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.06094) · [pdf](https://arxiv.org/pdf/2605.06094)</sub>
- **⭐ D-OPSD: On-Policy Self-Distillation for Continuously Tuning Step-Distilled Diffusion Models** — Uses same-lineage or self-generated signal with token distribution matching for generative image or video. `privileged-context` `representation`<br>
  <sub>Dengyang Jiang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.05204) · [pdf](https://arxiv.org/pdf/2605.05204) · [code](https://github.com/vvvvvjdy/D-OPSD)</sub>
- **⭐ Learn where to Click from Yourself: On-Policy Self-Distillation for GUI Grounding** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Yan Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.00642) · [pdf](https://arxiv.org/pdf/2605.00642)</sub>
- **OPSD-V: On-Policy Self-Distillation for Post-Training Few-Step Autoregressive Video Generators** — Uses same-lineage or self-generated signal with preference or ranking for generative image or video. `self-copy` `trajectory`<br>
  <sub>Hongyu Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.08766) · [pdf](https://arxiv.org/pdf/2607.08766) · [code](https://github.com/MeiGen-AI/OPSD-V)</sub>
- **ProLaViT: Learning Progressive Latent Visual Thoughts in Structured Latent Space** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via representation or feature matching. `internal-view` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2607.02907) · [pdf](https://arxiv.org/pdf/2607.02907)</sub>
- **UCOB: Learning to Utilize and Evolve Agentic Skills via Credit-Aware On-Policy Bidirectional Self-Distillation** — Uses self-revision or hindsight view with RL plus dense distillation for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Songjun Tu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.29502) · [pdf](https://arxiv.org/pdf/2606.29502)</sub>
- **V-Zero: Answer-Label-Free On-Policy Distillation with Contrastive Evidence Gating for Fine-Grained Visual Reasoning** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `self-generated` `self-distill`<br>
  <sub>Haoxiang Sun et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.25319) · [pdf](https://arxiv.org/pdf/2606.25319) · [code](https://github.com/eVI-group-SCU/V-Zero)</sub>
- **Visual-OPSD: Cross-Modal On-Policy Self-Distillation for Efficient Unified Multimodal Reasoning** — Uses privileged same-model view with token distribution matching for multimodal or VLM. `privileged-context` `representation`<br>
  <sub>Pengyu Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.18974) · [pdf](https://arxiv.org/pdf/2606.18974)</sub>
- **Seeing Before Reasoning: Decoupling Perception and Reasoning for Shortcut-Resilient Multimodal On-Policy Self-Distillation** — Uses frozen or earlier copy with sequence or behavior matching for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Sihan Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.19120) · [pdf](https://arxiv.org/pdf/2606.19120) · [code](https://github.com/OedoSoldier/ViGOS)</sub>
- **Trust the Right Teacher: Quality-Aware Self-Distillation for GUI Grounding** — Uses own outputs or same-policy view with sequence or behavior matching for multimodal or VLM. `self-copy` `logit-KL`<br>
  <sub>Jingyuan Huang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.18101) · [pdf](https://arxiv.org/pdf/2606.18101)</sub>
- **TeleStyle V2: Beyond Content-Preserving Style Transfer with Self-Distillation and Distribution-Matching-Distillation** — An earlier version of the language-conditioned image editor generates training triplets for its successor. `self-copy` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.20709) · [pdf](https://arxiv.org/pdf/2606.20709)</sub>
- **OmniOPSD: Rationale-Privileged On-Policy Self-Distillation for Affective Computing** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Zebang Cheng et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.15920) · [pdf](https://arxiv.org/pdf/2606.15920)</sub>
- **Self-Distillation Policy Optimization via Visual Feedback: Bridging Code and Visual Artifacts** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `RL`<br>
  <sub>Haoyu Dong · arXiv 2026 · [abs](https://arxiv.org/abs/2606.10334) · [pdf](https://arxiv.org/pdf/2606.10334)</sub>
- **Beyond Absolute Imitation: Anchored Residual Guidance for Privileged On-Policy Distillation** — Uses self-revision or hindsight view with self-training or SFT for multimodal or VLM. `privileged-context` `self-training`<br>
  <sub>Wenhao Zhang · arXiv 2026 · [abs](https://arxiv.org/abs/2606.10385) · [pdf](https://arxiv.org/pdf/2606.10385)</sub>
- **Thinking Without Images: Internalizing Visual Manipulation with On-Policy Self-Distillation** — Uses privileged same-model view with sequence or behavior matching for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Yishuo Cai et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.08719) · [pdf](https://arxiv.org/pdf/2606.08719)</sub>
- **Teaching the Way, Not the Answer: Privileged Tutoring Distillation for Multimodal Policy Optimization** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Shizhe Xiang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.07000) · [pdf](https://arxiv.org/pdf/2606.07000) · [code](https://github.com/XszNeverSleep/PTD-PO)</sub>
- **ViCuR: Visual Cues as Recoverable Privilege for Multimodal On-Policy Distillation** — Uses privileged same-model view with representation matching for multimodal or VLM. `privileged-context` `representation`<br>
  <sub>Kanghui Tian et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.05718) · [pdf](https://arxiv.org/pdf/2606.05718) · [code](https://github.com/tiankanghui/ViCuR)</sub>
- **Learning Visual Spatial Planning from Symbolic State via Modality-Gap-Aware Self-Distillation** — Uses privileged same-model view with representation matching for multimodal or VLM. `privileged-context` `representation`<br>
  <sub>Haocheng Luo et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.06076) · [pdf](https://arxiv.org/pdf/2606.06076)</sub>
- **Rethinking Continual Experience Internalization for Self-Evolving LLM Agents** — Uses same-lineage or self-generated signal with sequence or behavior matching for multimodal or VLM. `self-generated` `self-training`<br>
  <sub>Jingwen Chen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.04703) · [pdf](https://arxiv.org/pdf/2606.04703) · [code](https://github.com/RUCBM/ExpInternalization)</sub>
- **World Models Meet Language Models: On the Complementarity of Concrete and Abstract Reasoning** — Uses privileged same-model view with sequence or behavior matching for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Yucheng Zhou et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.03603) · [pdf](https://arxiv.org/pdf/2606.03603) · [code](https://github.com/yczhou001/PF-OPSD)</sub>
- **Weak Critics Make Strong Learners: On-Policy Critique Distillation for Scalable Oversight** — Uses same-lineage or self-generated signal with preference or ranking for multimodal or VLM. `self-generated` `preference`<br>
  <sub>Can Jin et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.00424) · [pdf](https://arxiv.org/pdf/2606.00424)</sub>
- **TRACER: Persistent Regularization for Robust Multimodal Finetuning** — Self-teaching with EMA, momentum, or recent historical copy of the same model, via paper-specific self-distillation objective. `EMA-teacher` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.29380) · [pdf](https://arxiv.org/pdf/2605.29380)</sub>
- **GAPD: Gold-Action Policy Distillation for Agentic Reinforcement Learning in Knowledge Base Question Answering** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Xin Sun et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.29584) · [pdf](https://arxiv.org/pdf/2605.29584)</sub>
- **OISD: On-Policy Internal Self-Distillation of Language Models** — Uses internal cross-depth view with representation matching for multimodal or VLM. `internal-view` `representation`<br>
  <sub>Xinyu Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.29089) · [pdf](https://arxiv.org/pdf/2605.29089)</sub>
- **When Are Teacher Tokens Reliable? Position-Weighted On-Policy Self-Distillation for Reasoning** — Uses privileged same-model view with token distribution matching for reasoning or general LLM. `privileged-context` `logit-KL`<br>
  <sub>Xiaogeng Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.21606) · [pdf](https://arxiv.org/pdf/2605.21606) · [code](https://github.com/SaFo-Lab/PW-OPSD)</sub>
- **GenEvolve: Self-Evolving Image Generation Agents via Tool-Orchestrated Visual Experience Distillation** — Self-teaching with same model under privileged, feedback, or hindsight context, via token or logit distribution matching. `privileged-context` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.21605) · [pdf](https://arxiv.org/pdf/2605.21605)</sub>
- **Reinforcing Human Behavior Simulation via Verbal Feedback** — Uses privileged same-model view with RL plus dense distillation for multimodal or VLM. `privileged-context` `self-distill`<br>
  <sub>Weiwei Sun et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.20506) · [pdf](https://arxiv.org/pdf/2605.20506)</sub>
- **Preferences Order, Ratings Anchor: From Fused Expert Aesthetic Ground Truth to Self-Distillation** — Self-teaching with same-model self copy, via preference or ranking objective. `self-copy` `preference`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.19776) · [pdf](https://arxiv.org/pdf/2605.19776)</sub>
- **Vision-OPD: Learning to See Fine Details for Multimodal LLMs via On-Policy Self-Distillation** — Uses privileged same-model view with token distribution matching for multimodal or VLM. `privileged-context` `logit-KL`<br>
  <sub>Qianhao Yuan et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.18740) · [pdf](https://arxiv.org/pdf/2605.18740) · [code](https://github.com/VisionOPD/Vision-OPD)</sub>
- **Hide to See: Reasoning-prefix Masking for Visual-anchored Thinking in VLM Distillation** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.11651) · [pdf](https://arxiv.org/pdf/2605.11651)</sub>
- **Efficient LLM Reasoning via Variational Posterior Guidance with Efficiency Awareness** — Uses same-lineage or self-generated signal with RL plus dense distillation for multimodal or VLM. `self-generated` `self-distill`<br>
  <sub>Zizhao Chen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.11019) · [pdf](https://arxiv.org/pdf/2605.11019)</sub>
- **Structured Role-Aware Policy Optimization for Multimodal Reasoning** — Self-teaching with same-model self copy, via reinforcement learning or reward-shaped update. `self-copy` `RL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.07274) · [pdf](https://arxiv.org/pdf/2605.07274)</sub>
- **UniSD: Towards a Unified Self-Distillation Framework for Large Language Models** — Explicit unified LLM self-distillation framework. `EMA-teacher` `representation`<br>
  <sub>Yiqiao Jin et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.06597) · [pdf](https://arxiv.org/pdf/2605.06597) · [code](https://github.com/Ahren09/UniSD)</sub>
- **Scaling Self-Play with Self-Guidance** — Solver, conjecturer, and guide roles are same-model self-play copies under the broad project rule. `self-copy` `self-training`<br>
  <sub>Luke Bailey et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.20209) · [pdf](https://arxiv.org/pdf/2604.20209)</sub>
- **Enhancing Mixture-of-Experts Specialization via Cluster-Aware Upcycling** — An ensemble of the upcycled CLIP model's own experts supplies routing guidance. `self-copy` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.13508) · [pdf](https://arxiv.org/pdf/2604.13508)</sub>
- **GoldiCLIP: The Goldilocks Approach for Balancing Explicit Supervision for Language-Image Pretraining** — Self-teaching with same model across modality, resolution, or input views, via representation or feature matching. `internal-view` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.24804) · [pdf](https://arxiv.org/pdf/2603.24804)</sub>
- **UltrasoundAgents: Hierarchical Multi-Agent Evidence-Chain Reasoning for Breast Ultrasound Diagnosis** — Self-teaching with same-model self copy, via sequence imitation or self-training. `self-copy` `self-training`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.10852) · [pdf](https://arxiv.org/pdf/2603.10852)</sub>
- **Reading, Not Thinking: Understanding and Bridging the Modality Gap When Text Becomes Pixels in Multimodal LLMs** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.09095) · [pdf](https://arxiv.org/pdf/2603.09095)</sub>
- **OOD-MMSafe: Advancing MLLM Safety from Harmful Intent to Hidden Consequences** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via token or logit distribution matching. `internal-view` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.09706) · [pdf](https://arxiv.org/pdf/2603.09706)</sub>
- **Through the Lens of Contrast: Self-Improving Visual Reasoning in VLMs** — VC-STaR uses contrastive image-question pairs to make the same VLM generate less hallucinatory rationales for SFT. Self-taught VLM, contrastive visual context. OpenReview source verified, arXiv mirror not yet resolved. `self-generated` `self-distill`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2603.02556) · [pdf](https://arxiv.org/pdf/2603.02556) · [OpenReview](https://openreview.net/forum?id=ZymCPON45y)</sub>
- **SPARE: Self-distillation for PARameter-Efficient Removal** — Self-teaching with same-model self copy, via trajectory or consistency matching. `self-copy` `trajectory`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.07058) · [pdf](https://arxiv.org/pdf/2602.07058)</sub>
- **FRISM: Fine-Grained Reasoning Injection via Subspace-Level Model Merging for Vision-Language Models** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2601.21187) · [pdf](https://arxiv.org/pdf/2601.21187)</sub>
- **UniCorn: Towards Self-Improving Unified Multimodal Models through Self-Generated Supervision** — The unified multimodal model creates its own cross-modal supervision and retrains. `self-generated` `self-distill`<br>
  <sub>ACL 2026 · [abs](https://arxiv.org/abs/2601.03193) · [pdf](https://arxiv.org/pdf/2601.03193) · [ACL](https://aclanthology.org/2026.acl-long.621/)</sub>
- **Thinking as Society: Multi-Social-Agent Self-Distillation for Multimodal Misinformation Detection** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `logit-KL`<br>
  <sub>ICLR 2026 · [OpenReview](https://openreview.net/forum?id=nHW64r5KFG) · [page](https://openreview.net/forum?id=nHW64r5KFG)</sub>
- **SafeGRPO: Self-Rewarded Multimodal Safety Alignment via Rule-Governed Policy Optimization** — The MLLM derives rule-governed rewards from its own outputs for safety RL. `self-generated` `RL`<br>
  <sub>CVPR 2026 · [CVPR](https://openaccess.thecvf.com/content/CVPR2026/html/Rong_SafeGRPO_Self-Rewarded_Multimodal_Safety_Alignment_via_Rule-Governed_Policy_Optimization_CVPR_2026_paper.html)</sub>
- **LOREAL: Mitigating Low-Resolution Challenges in Vision-Language Models with Attribute-driven Prompt Self-Distillation** — Attribute-rich prompted predictions teach the same VLM under low-resolution input. `self-generated` `logit-KL`<br>
  <sub>CVPR 2026 · [CVPR](https://openaccess.thecvf.com/content/CVPR2026/html/Wang_LOREAL_Mitigating_Low-Resolution_Challenges_in_Vision-Language_Models_with_Attribute-driven_Prompt_CVPR_2026_paper.html)</sub>
- **Counteracting the Matthew Effect in Self-Improvement of LVLMs through Head-Tail Re-balancing** — Reweights self-generated multimodal data to stop easy examples from dominating improvement. `self-generated` `self-distill`<br>
  <sub>ACL 2026 · [ACL](https://aclanthology.org/2026.acl-long.1010/)</sub>
- **Consensus Entropy: Harnessing Multi-VLM Agreement for Self-Verifying and Self-Improving OCR** — Multiple samples or copies of the VLM provide a consensus pseudo-label and confidence signal. `self-generated` `self-distill`<br>
  <sub>CVPR 2026 · [CVPR](https://openaccess.thecvf.com/content/CVPR2026/html/Zhang_Consensus_Entropy_Harnessing_Multi-VLM_Agreement_for_Self-Verifying_and_Self-Improving_OCR_CVPR_2026_paper.html)</sub>
- **Aligning Large Language Models via Fully Self-Synthetic Data** — The same model family generates the instruction, response, critique, and preference supervision used for alignment. `self-generated` `preference`<br>
  <sub>ACL 2026 · [ACL](https://aclanthology.org/2026.acl-long.1595/)</sub>
- **Boosting Medical Vision-Language Pretraining via Momentum Self-Distillation under Limited Computing Resources** — Uses EMA or momentum copy with self-training or SFT for multimodal or VLM. `EMA-teacher` `self-training`<br>
  <sub>Phuc Pham et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2512.02438) · [pdf](https://arxiv.org/pdf/2512.02438) · [code](https://github.com/phphuc612/MSD)</sub>
- **FarSLIP: Discovering Effective CLIP Adaptation for Fine-Grained Remote Sensing Understanding** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2511.14901) · [pdf](https://arxiv.org/pdf/2511.14901)</sub>
- **From Hindsight to Foresight: Self-Encouraged Hindsight Distillation for Knowledge-based Visual Question Answering** — Self-teaching with same model under privileged, feedback, or hindsight context, via paper-specific self-distillation objective. `privileged-context` `self-distill`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2511.11132) · [pdf](https://arxiv.org/pdf/2511.11132)</sub>
- **Metis-SPECS: Decoupling Multimodal Learning via Self-distilled Preference-based Cold Start** — A VLM creates introspective chosen-rejected pairs for DPO before RLVR. Self-generated preference, VLM cold start. OpenReview source verified, arXiv mirror not yet resolved. `self-copy` `preference`<br>
  <sub>Kun Chen et al. · ICLR 2026 · [abs](https://arxiv.org/abs/2510.25801) · [pdf](https://arxiv.org/pdf/2510.25801) · [OpenReview](https://openreview.net/forum?id=oNmMv7Lcj5)</sub>
- **GranViT: A Fine-Grained Vision Model With Autoregressive Perception For MLLMs** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2510.21501) · [pdf](https://arxiv.org/pdf/2510.21501)</sub>
- **Catching the Details: Self-Distilled RoI Predictors for Fine-Grained MLLM Perception** — Internal MLLM attention maps are cleaned into pseudo-labels that train a fast region predictor. Internal attention teacher, routed visual perception. OpenReview source verified, arXiv mirror not yet resolved. `self-copy` `representation`<br>
  <sub>Yuheng Shi et al. · ICLR 2026 · [abs](https://arxiv.org/abs/2509.16944) · [pdf](https://arxiv.org/pdf/2509.16944) · [OpenReview](https://openreview.net/forum?id=Cox6AaRyan) · [code](https://github.com/YuHengsss/SD-RPN)</sub>
- **Vision-Zero: Scalable VLM Self-Evolution via Multi-Agent Self-Play** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2509.25541) · [pdf](https://arxiv.org/pdf/2509.25541) · [OpenReview](https://openreview.net/forum?id=s00SNXREV6)</sub>
- **UniLiP: Adapting CLIP for Unified Multimodal Understanding, Generation and Editing** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2507.23278) · [pdf](https://arxiv.org/pdf/2507.23278)</sub>
- **PUMA: Layer-Pruned Language Model for Efficient Unified Multimodal Retrieval with Modality-Adaptive Learning** — Dropped deep layers of an MLLM supervise its retained shallow layers. `internal-view` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2507.08064) · [pdf](https://arxiv.org/pdf/2507.08064)</sub>
- **RSDiX: Lightweight and Data-Efficient VLMs for Remote Sensing through Self-Distillation** — Makes remote-sensing VLMs lighter and more data-efficient through self-distillation. `self-copy` `representation`<br>
  <sub>Andrea Terlizzi et al. · arXiv 2025 · [page](https://doi.org/10.1109/IJCNN64981.2025.11228553) · [doi](https://doi.org/10.1109/IJCNN64981.2025.11228553) · [code](https://github.com/NeuRoNeLab/RSDiX-CLIP)</sub>
- **ATAS: Any-to-Any Self-Distillation for Enhanced Open-Vocabulary Dense Prediction** — CLIP transfers its own knowledge across representation levels using unlabeled images. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2506.08678) · [pdf](https://arxiv.org/pdf/2506.08678)</sub>
- **VReST: Enhancing Reasoning in Large Vision-Language Models through Tree Search and Self-Reward Mechanism** — The same LVLM supplies step rewards during multimodal MCTS. `self-generated` `self-distill`<br>
  <sub>ACL 2025 · [abs](https://arxiv.org/abs/2506.08691) · [pdf](https://arxiv.org/pdf/2506.08691) · [ACL](https://aclanthology.org/2025.acl-long.199/)</sub>
- **Decoupled Global-Local Alignment for Improving Compositional Understanding** — Self-teaching with EMA, momentum, or recent historical copy of the same model, via representation or feature matching. `EMA-teacher` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2504.16801) · [pdf](https://arxiv.org/pdf/2504.16801)</sub>
- **SDRT: Enhance Vision-Language Models by Self-Distillation with Diverse Reasoning Traces** — Uses same-lineage or self-generated signal with sequence or behavior matching for multimodal or VLM. `internal-view` `self-distill`<br>
  <sub>Guande Wu et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2503.01754) · [pdf](https://arxiv.org/pdf/2503.01754)</sub>
- **FCoT-VL:Advancing Text-oriented Large Vision-Language Models with Efficient Visual Token Compression** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2502.18512) · [pdf](https://arxiv.org/pdf/2502.18512)</sub>
- **rStar-Math: Small LLMs Can Master Math Reasoning with Self-Evolved Deep Thinking** — The same model family bootstraps math reasoning from self-evolved search and process supervision. `self-generated` `preference`<br>
  <sub>Xinyu Guan et al. · ICML 2025 · [abs](https://arxiv.org/abs/2501.04519) · [pdf](https://arxiv.org/pdf/2501.04519) · [ICML](https://proceedings.mlr.press/v267/guan25f.html) · [code](https://github.com/microsoft/rStar/tree/rStar-math) · [code](https://github.com/microsoft/rStar)</sub>
- **Vision-Language Models Can Self-Improve Reasoning via Reflection** — A VLM reflects on its own mistakes and trains on corrected multimodal rationales. `self-generated` `self-distill`<br>
  <sub>NAACL 2025 · [NAACL](https://aclanthology.org/2025.naacl-long.447/)</sub>
- **UI-Genie: A Self-Improving Approach for Iteratively Boosting MLLM-based Mobile GUI Agents** — The mobile MLLM agent generates, evaluates, and reuses its own interaction trajectories. `self-generated` `self-distill`<br>
  <sub>NeurIPS 2025 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/dd1577afd396928ed64216f3f1fd5556-Abstract-Conference.html)</sub>
- **ReCoT: Reflective Self-Correction Training for Mitigating Confirmation Bias in Large Vision-Language Models** — The LVLM trains on its own reflection and correction trajectories. `self-generated` `self-distill`<br>
  <sub>ICCV 2025 · [ICCV](https://openaccess.thecvf.com/content/ICCV2025/html/Qu_ReCoT_Reflective_Self-Correction_Training_for_Mitigating_Confirmation_Bias_in_Large_ICCV_2025_paper.html)</sub>
- **R2-MultiOmnia: Leading Multilingual Multimodal Reasoning via Self-Training** — The unified MLLM learns from its own multilingual multimodal reasoning data. `self-generated` `self-training`<br>
  <sub>ACL 2025 · [ACL](https://aclanthology.org/2025.acl-long.402/)</sub>
- **From Trial to Triumph: Advancing Long Video Understanding via Visual Context Sample Scaling and Self-reward Alignment** — A video MLLM scores its own context selections and trains with the resulting self-reward. `self-generated` `self-distill`<br>
  <sub>ICCV 2025 · [ICCV](https://openaccess.thecvf.com/content/ICCV2025/html/Suo_From_Trial_to_Triumph_Advancing_Long_Video_Understanding_via_Visual_ICCV_2025_paper.html)</sub>
- **PLPP: Prompt Learning with Perplexity Is Self-Distillation for Vision-Language Models** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2412.15277) · [pdf](https://arxiv.org/pdf/2412.15277)</sub>
- **Unbiased Region-Language Alignment for Open-Vocabulary Dense Prediction** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2412.06244) · [pdf](https://arxiv.org/pdf/2412.06244)</sub>
- **COSMOS: Cross-Modality Self-Distillation for Vision Language Pre-training** — Image and text branches of one VLM teach complementary information to each other. `internal-view` `representation`<br>
  <sub>Sanghwan Kim et al. · CVPR 2025 · [abs](https://arxiv.org/abs/2412.01814) · [pdf](https://arxiv.org/pdf/2412.01814) · [CVPR](https://openaccess.thecvf.com/content/CVPR2025/html/Kim_COSMOS_Cross-Modality_Self-Distillation_for_Vision_Language_Pre-training_CVPR_2025_paper.html) · [code](https://github.com/ExplainableML/cosmos)</sub>
- **STEP: Enhancing Video-LLMs' Compositional Reasoning by Spatio-Temporal Graph-guided Self-Training** — A Video-LLM uses its own graph-guided rationales as self-training data. `self-generated` `self-training`<br>
  <sub>CVPR 2025 · [abs](https://arxiv.org/abs/2412.00161) · [pdf](https://arxiv.org/pdf/2412.00161) · [CVPR](https://openaccess.thecvf.com/content/CVPR2025/html/Qiu_STEP_Enhancing_Video-LLMs_Compositional_Reasoning_by_Spatio-Temporal_Graph-guided_Self-Training_CVPR_2025_paper.html)</sub>
- **SILMM: Self-Improving Large Multimodal Models for Compositional Text-to-Image Generation** — The multimodal model critiques generated images and learns from the resulting preference signal. `self-generated` `preference`<br>
  <sub>CVPR 2025 · [abs](https://arxiv.org/abs/2412.05818) · [pdf](https://arxiv.org/pdf/2412.05818) · [CVPR](https://openaccess.thecvf.com/content/CVPR2025/html/Qu_SILMM_Self-Improving_Large_Multimodal_Models_for_Compositional_Text-to-Image_Generation_CVPR_2025_paper.html)</sub>
- **Diving into Self-Evolving Training for Multimodal Reasoning** — The MLLM generates and filters multimodal reasoning traces over iterative training rounds. VLM self-training, multimodal reasoning. `self-generated` `self-training`<br>
  <sub>ICML 2025 · [abs](https://arxiv.org/abs/2412.17451) · [pdf](https://arxiv.org/pdf/2412.17451) · [ICML](https://proceedings.mlr.press/v267/liu25aj.html)</sub>
- **Diffusion Self-Distillation for Zero-Shot Customized Image Generation** — Self-teaching with same model across modality, resolution, or input views, via trajectory or consistency matching. `internal-view` `trajectory`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2411.18616) · [pdf](https://arxiv.org/pdf/2411.18616)</sub>
- **ElastiFormer: Learned Redundancy Reduction in Transformer via Self-Distillation** — The full pretrained Transformer supervises elastic subnetworks of the same LLM or VLM. `self-copy` `self-distill`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2411.15281) · [pdf](https://arxiv.org/pdf/2411.15281)</sub>
- **SELF-EVOLVED REWARD LEARNING FOR LLMS** — The policy evolves its own reward supervision rather than relying on a fixed external reward model. Self-reward, alignment. `self-generated` `self-distill`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2411.00418) · [pdf](https://arxiv.org/pdf/2411.00418) · [ICLR](https://iclr.cc/virtual/2025/poster/29197)</sub>
- **DetailCLIP: Detail-Oriented CLIP for Fine-Grained Tasks** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2409.06809) · [pdf](https://arxiv.org/pdf/2409.06809)</sub>
- **Your Weak LLM is Secretly a Strong Teacher for Alignment** — A weak model evaluates and constructs preference supervision that improves its own aligned policy. Self-judge, weak-to-strong signal extraction. `self-generated` `preference`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2409.08813) · [pdf](https://arxiv.org/pdf/2409.08813) · [ICLR](https://iclr.cc/virtual/2025/poster/28137)</sub>
- **Safeguard Text-to-Image Diffusion Models with Human Feedback Inversion** — Self-teaching with same model's generated data or an earlier checkpoint, via trajectory or consistency matching. `frozen/earlier` `trajectory`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2407.21032) · [pdf](https://arxiv.org/pdf/2407.21032)</sub>
- **Video-STaR: Self-Training Enables Video Instruction Tuning with Any Supervision** — A video LM turns available labels into its own question-answer and rationale data, then retrains. VLM self-training, video. `self-generated` `self-training`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2407.06189) · [pdf](https://arxiv.org/pdf/2407.06189) · [ICLR](https://iclr.cc/virtual/2025/poster/30101)</sub>
- **Re-ReST: Reflection-Reinforced Self-Training for Language Agents** — The language agent generates its own trajectories and a reflection stage improves them for self-training. `privileged-context` `self-training`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2406.01495) · [pdf](https://arxiv.org/pdf/2406.01495)</sub>
- **Self-Training Large Language and Vision Assistant for Medical Question Answering** — A medical LVLM trains on its own selected rationales and answers. `self-generated` `self-training`<br>
  <sub>EMNLP 2024 · [abs](https://arxiv.org/abs/2406.19973) · [pdf](https://arxiv.org/pdf/2406.19973) · [EMNLP](https://aclanthology.org/2024.emnlp-main.1119/)</sub>
- **Calibrated Self-Rewarding Vision Language Models** — A VLM judges and calibrates its own outputs to construct alignment preferences. `self-generated` `preference`<br>
  <sub>NeurIPS 2024 · [abs](https://arxiv.org/abs/2405.14622) · [pdf](https://arxiv.org/pdf/2405.14622) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/5c20c00504e0c049ec2370d0cceaf3c4-Abstract-Conference.html)</sub>
- **PEVA-Net: Prompt-Enhanced View Aggregation Network for Zero/Few-Shot Multi-View 3D Shape Recognition** — The few-shot CLIP view is supervised by the same model's zero-shot descriptor. `internal-view` `representation`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2404.19168) · [pdf](https://arxiv.org/pdf/2404.19168)</sub>
- **TTD: Text-Tag Self-Distillation Enhancing Image-Text Alignment in CLIP to Alleviate Single Tag Bias** — CLIP transfers its own text and tag relations across views. `self-copy` `representation`<br>
  <sub>Sanghyun Jo et al. · ECCV 2024 · [abs](https://arxiv.org/abs/2404.00384) · [pdf](https://arxiv.org/pdf/2404.00384) · [ECCV](https://eccv.ecva.net/virtual/2024/poster/2259) · [code](https://github.com/shjo-april/TTD)</sub>
- **Editing Massive Concepts in Text-to-Image Diffusion Models** — Self-teaching with same-model self copy, via trajectory or consistency matching. `self-copy` `trajectory`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2403.13807) · [pdf](https://arxiv.org/pdf/2403.13807)</sub>
- **Strengthening Multimodal Large Language Model with Bootstrapped Preference Optimization** — The MLLM bootstraps preference pairs from its own generations before preference optimization. `self-generated` `preference`<br>
  <sub>ECCV 2024 · [abs](https://arxiv.org/abs/2403.08730) · [pdf](https://arxiv.org/pdf/2403.08730) · [ECCV](https://eccv.ecva.net/virtual/2024/poster/1993)</sub>
- **BitDistiller: Unleashing the Potential of Sub-4-Bit LLMs via Self-Distillation** — The full-precision checkpoint teaches its own quantized copy. `internal-view` `logit-KL`<br>
  <sub>Dayou Du et al. · ACL 2024 · [abs](https://arxiv.org/abs/2402.10631) · [pdf](https://arxiv.org/pdf/2402.10631) · [ACL](https://aclanthology.org/2024.acl-long.7/) · [code](https://github.com/DD-DuDa/BitDistiller)</sub>
- **Overcoming the Pitfalls of Vision-Language Model Finetuning for OOD Generalization** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2401.15914) · [pdf](https://arxiv.org/pdf/2401.15914)</sub>
- **Self-Training Large Language Models for Improved Visual Program Synthesis With Visual Reinforcement** — A code-generating LLM learns from its own visually executed programs. `self-generated` `RL`<br>
  <sub>CVPR 2024 · [CVPR](https://openaccess.thecvf.com/content/CVPR2024/html/Khan_Self-Training_Large_Language_Models_for_Improved_Visual_Program_Synthesis_With_CVPR_2024_paper.html)</sub>
- **Enhancing Large Vision Language Models with Self-Training on Image Comprehension** — The same LVLM creates and filters image-comprehension instruction data for its next training round. `self-generated` `self-training`<br>
  <sub>NeurIPS 2024 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ed45d6a03de84cc650cae0655f699356-Abstract-Conference.html)</sub>
- **Can LLMs Learn Uncertainty on Their Own? Expressing Uncertainty Effectively in A Self-Training Manner** — The model generates and learns its own confidence supervision. `self-generated` `self-training`<br>
  <sub>EMNLP 2024 · [EMNLP](https://aclanthology.org/2024.emnlp-main.1205/)</sub>
- **Expediting Contrastive Language-Image Pretraining via Self-distilled Encoders** — Self-teaching with EMA, momentum, or recent historical copy of the same model, via representation or feature matching. `EMA-teacher` `representation`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2312.12659) · [pdf](https://arxiv.org/pdf/2312.12659)</sub>
- **SILC: Improving Vision Language Pretraining with Self-Distillation** — A global image-text teacher view supervises local and masked views in the same VLM. `EMA-teacher` `representation`<br>
  <sub>Muhammad Ferjad Naeem et al. · ECCV 2024 · [abs](https://arxiv.org/abs/2310.13355) · [pdf](https://arxiv.org/pdf/2310.13355) · [ECCV](https://eccv.ecva.net/virtual/2024/poster/2257) · [code](https://github.com/google-research/silc)</sub>
- **Learning Mask-aware CLIP Representations for Zero-Shot Segmentation** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2310.00240) · [pdf](https://arxiv.org/pdf/2310.00240)</sub>
- **Self-Alignment with Instruction Backtranslation** — The model turns unlabeled text into instruction-response pairs and fine-tunes on this self-generated supervision. Self-generated data and sequence imitation. `self-generated` `self-training`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2308.06259) · [pdf](https://arxiv.org/pdf/2308.06259) · [ICLR](https://iclr.cc/virtual/2024/poster/19571)</sub>
- **Language-based Action Concept Spaces Improve Video Self-Supervised Learning** — A CLIP-derived video model is trained under self-distillation in a language-defined action-concept space. `self-copy` `representation`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2307.10922) · [pdf](https://arxiv.org/pdf/2307.10922)</sub>
- **Towards Safe Self-Distillation of Internet-Scale Text-to-Image Diffusion Models** — Self-teaching with same-model self copy, via trajectory or consistency matching. `self-copy` `trajectory`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2307.05977) · [pdf](https://arxiv.org/pdf/2307.05977)</sub>
- **SmartTrim: Adaptive Tokens and Attention Pruning for Efficient Vision-Language Models** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via representation or feature matching. `internal-view` `representation`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2305.15033) · [pdf](https://arxiv.org/pdf/2305.15033)</sub>
- **CM-MaskSD: Cross-Modality Masked Self-Distillation for Referring Image Segmentation** — Shared-weight masked and unmasked CLIP branches provide the distillation signal in a vision-language task. `internal-view` `representation`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2305.11481) · [pdf](https://arxiv.org/pdf/2305.11481)</sub>
- **Language Model Self-improvement by Reinforcement Learning Contemplation** — The same LM is conditioned on ground truth to contemplate its failed answer, then learns the improved response. Privileged answer and self-revision precursor to OPSD. `privileged-context` `RL`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2305.14483) · [pdf](https://arxiv.org/pdf/2305.14483) · [ICLR](https://iclr.cc/virtual/2024/poster/19526)</sub>
- **Q: How To Specialize Large Vision-Language Models to Data-Scarce VQA Tasks? A: Self-Train on Unlabeled Images!** — A large VLM pseudo-labels unlabeled target images and fine-tunes itself. `self-generated` `self-training`<br>
  <sub>CVPR 2023 · [CVPR](https://openaccess.thecvf.com/content/CVPR2023/html/Khan_Q_How_To_Specialize_Large_Vision-Language_Models_to_Data-Scarce_VQA_CVPR_2023_paper.html)</sub>
- **MaskCLIP: Masked Self-Distillation Advances Contrastive Language-Image Pretraining** — A CLIP model's full view and earlier state teach masked views of itself. `internal-view` `logit-KL`<br>
  <sub>CVPR 2023 · [CVPR](https://openaccess.thecvf.com/content/CVPR2023/html/Dong_MaskCLIP_Masked_Self-Distillation_Advances_Contrastive_Language-Image_Pretraining_CVPR_2023_paper.html)</sub>

### Safety, Alignment & Unlearning

<sub>24 papers</sub>

- **⭐ When Should the Teacher Move? Temporal Coupling and Stability in Self On-Policy Distillation** — Uses same-lineage or self-generated signal with token distribution matching for alignment or safety. `self-generated` `self-distill`<br>
  <sub>Haowei Guo et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.03532) · [pdf](https://arxiv.org/pdf/2606.03532)</sub>
- **The Role of Feedback Alignment in Self-Distillation** — Uses privileged same-model view with RL plus dense distillation for alignment or safety. `privileged-context` `self-distill`<br>
  <sub>Semih Kara et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.11173) · [pdf](https://arxiv.org/pdf/2606.11173)</sub>
- **SafeSteer: Localized On-Policy Distillation for Efficient Safety Alignment** — Uses same-lineage or self-generated signal with token distribution matching for alignment or safety. `self-generated` `logit-KL`<br>
  <sub>Hao Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.02530) · [pdf](https://arxiv.org/pdf/2606.02530)</sub>
- **On-Policy Consistency Training Improves LLM Safety with Minimal Capability Degradation** — Uses privileged same-model view with self-training or SFT for alignment or safety. `privileged-context` `self-training`<br>
  <sub>Andy Han et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.21834) · [pdf](https://arxiv.org/pdf/2605.21834)</sub>
- **FedSDR: Federated Self-Distillation with Rectification** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.18028) · [pdf](https://arxiv.org/pdf/2605.18028)</sub>
- **SHRED: Retain-Set-Free Unlearning via Self-Distillation with Logit Demotion** — Self-teaching with same-model self copy, via token or logit distribution matching. `self-copy` `logit-KL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.07482) · [pdf](https://arxiv.org/pdf/2605.07482)</sub>
- **OPSDL: On-Policy Self-Distillation for Long-Context Language Models** — Explicit on-policy self-distillation for long-context LLMs. `privileged-context` `logit-KL`<br>
  <sub>Xinsen Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.17535) · [pdf](https://arxiv.org/pdf/2604.17535)</sub>
- **Why Fine-Tuning Encourages Hallucinations and How to Fix It** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.15574) · [pdf](https://arxiv.org/pdf/2604.15574)</sub>
- **Attention Smoothing Is All You Need For Unlearning** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.01285) · [pdf](https://arxiv.org/pdf/2603.01285)</sub>
- **Know When You're Wrong: Aligning Confidence with Correctness for LLM Error Detection** — Self-teaching with same-model self copy, via sequence imitation or self-training. `self-copy` `self-training`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.06604) · [pdf](https://arxiv.org/pdf/2603.06604)</sub>
- **Semantic Self-Distillation for Language Model Uncertainty** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.04577) · [pdf](https://arxiv.org/pdf/2602.04577)</sub>
- **Triplets Better Than Pairs: Towards Stable and Effective Self-Play Fine-Tuning for LLMs** — A previous policy copy supplies triplet self-play supervision for the next iteration. `self-copy` `self-training`<br>
  <sub>Yibo Wang et al. · NeurIPS 2025 · [abs](https://arxiv.org/abs/2601.08198) · [pdf](https://arxiv.org/pdf/2601.08198) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/3a797b10ff20562b1ecee0d4e914c1c7-Abstract-Conference.html)</sub>
- **Unilogit: Robust Machine Unlearning for LLMs Using Uniform-Target Self-Distillation** — Uses same-lineage or self-generated signal with token distribution matching for alignment or safety. `frozen/earlier` `logit-KL`<br>
  <sub>Stefan Vasilev et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2505.06027) · [pdf](https://arxiv.org/pdf/2505.06027) · [code](https://github.com/eBay/unilogit-acl-2025)</sub>
- **Self-Evolved Preference Optimization for Enhancing Mathematical Reasoning in Small Language Models** — The model generates, corrects, and learns from its own mathematical preference data. `self-generated` `preference`<br>
  <sub>Joykirat Singh et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2503.04813) · [pdf](https://arxiv.org/pdf/2503.04813)</sub>
- **RSPO: Regularized Self-Play Alignment of Large Language Models** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICML 2026 · [abs](https://arxiv.org/abs/2503.00030) · [pdf](https://arxiv.org/pdf/2503.00030) · [ICML](https://icml.cc/virtual/2026/papers.html?filter=titles)</sub>
- **LongPO: Long Context Self-Evolution of Large Language Models through Short-to-Long Preference Optimization** — The model constructs short-versus-long preference data from its own behavior to extend context ability. Self-generated preferences, long context. `self-generated` `preference`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2502.13922) · [pdf](https://arxiv.org/pdf/2502.13922) · [ICLR](https://iclr.cc/virtual/2025/poster/28247)</sub>
- **SeRA: Self-Reviewing and Alignment of LLMs using Implicit Reward Margins** — An updated policy bootstraps preference pairs using its own implicit DPO reward margins. Earlier checkpoint, preference bootstrapping. `frozen/earlier` `preference`<br>
  <sub>ICLR 2025 · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2025/hash/fdcf2565ea86530d65b3622c06d90841-Abstract-Conference.html)</sub>
- **Meta-Rewarding Language Models: Self-Improving Alignment with LLM-as-a-Meta-Judge** — Extends self-rewarding by letting the same LLM judge and improve its own judging. `self-generated` `self-distill`<br>
  <sub>EMNLP 2025 · [EMNLP](https://aclanthology.org/2025.emnlp-main.583/)</sub>
- **SPaR: Self-Play with Tree-Search Refinement to Improve Instruction-Following in Large Language Models** — One model generates and refines candidates through self-play tree search, then learns preferences. Self-play, search, instruction following. `frozen/earlier` `preference`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2412.11605) · [pdf](https://arxiv.org/pdf/2412.11605) · [ICLR](https://iclr.cc/virtual/2025/poster/30675)</sub>
- **CREAM: Consistency Regularized Self-Rewarding Language Models** — Adds consistency regularization to iterative self-rewarding preference learning. Self-judge, uncertainty and stability. `self-generated` `preference`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2410.12735) · [pdf](https://arxiv.org/pdf/2410.12735) · [ICLR](https://iclr.cc/virtual/2025/poster/29403)</sub>
- **Self-Play Preference Optimization for Language Model Alignment** — SPPO treats the policy as both player and opponent and optimizes relative win rates. Self-play preference optimization, direct SPIN successor. `frozen/earlier` `preference`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2405.00675) · [pdf](https://arxiv.org/pdf/2405.00675) · [ICLR](https://proceedings.iclr.cc/paper_files/paper/2025/hash/e48fa1c4f08fd1ae35d5df8352c3106d-Abstract-Conference.html)</sub>
- **UNDIAL: Self-Distillation with Adjusted Logits for Robust Unlearning in Large Language Models** — An adjusted copy of the same LM supplies targets that preserve retained behavior during unlearning. `self-copy` `logit-KL`<br>
  <sub>NAACL 2025 · [abs](https://arxiv.org/abs/2402.10052) · [pdf](https://arxiv.org/pdf/2402.10052) · [NAACL](https://aclanthology.org/2025.naacl-long.444/)</sub>
- **Self-Play Fine-Tuning Converts Weak Language Models to Strong Language Models** — Same-lineage iterative self-play uses an earlier policy as the negative or opponent. `frozen/earlier` `preference`<br>
  <sub>Zixiang Chen et al. · ICML 2024 · [abs](https://arxiv.org/abs/2401.01335) · [pdf](https://arxiv.org/pdf/2401.01335) · [ICML](https://proceedings.mlr.press/v235/chen24j.html) · [code](https://github.com/uclaml/SPIN)</sub>
- **Training Language Models with Language Feedback at Scale** — Same language model generates feedback-conditioned refinements that are distilled into the unconditioned policy. `frozen/earlier` `self-training`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2303.16755) · [pdf](https://arxiv.org/pdf/2303.16755)</sub>

### Multilingual

<sub>4 papers</sub>

- **⭐ Multilingual Safety Alignment via Self-Distillation** — Uses same-lineage or self-generated signal with sequence or behavior matching for alignment or safety. `self-copy` `self-distill`<br>
  <sub>Ruiyang Qin et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.02971) · [pdf](https://arxiv.org/pdf/2605.02971)</sub>
- **Boosting LLM Translation Skills without General Ability Loss via Rationale Distillation** — Self-teaching with same model's generated data or an earlier checkpoint, via sequence imitation or self-training. `frozen/earlier` `self-training`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2410.13944) · [pdf](https://arxiv.org/pdf/2410.13944)</sub>
- **Enhancing Multilingual Capabilities of Large Language Models through Self-Distillation from Resource-Rich Languages** — SDRRL uses the same multilingual LLM in a resource-rich language as teacher for low-resource behavior. `self-copy` `self-distill`<br>
  <sub>Yuanchi Zhang et al. · ACL 2024 · [abs](https://arxiv.org/abs/2402.12204) · [pdf](https://arxiv.org/pdf/2402.12204) · [ACL](https://aclanthology.org/2024.acl-long.603/)</sub>
- **Self-Distilled Quantization: Achieving High Compression Rates in Transformer-Based Language Models** — A full-precision multilingual language model supervises its own quantized copy. `self-copy` `self-distill`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2307.05972) · [pdf](https://arxiv.org/pdf/2307.05972)</sub>

### Diffusion & Generative Models

<sub>2 papers</sub>

- **DiPOD: Diffusion Policy Optimization without Drifting Apart** — Self-teaching with same-model self copy, via reinforcement learning or reward-shaped update. `self-copy` `RL`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.13795) · [pdf](https://arxiv.org/pdf/2606.13795)</sub>
- **Data-Efficient Autoregressive-to-Diffusion Language Models via On-Policy Distillation** — Uses same-lineage or self-generated signal with token distribution matching for diffusion language model. `self-generated` `logit-KL`<br>
  <sub>Xingyu Su et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.06712) · [pdf](https://arxiv.org/pdf/2606.06712) · [code](https://github.com/divelab/OPDLM)</sub>

### Efficiency & Compression

<sub>9 papers</sub>

- **⭐ Self-Distilled Policy Gradient** — Uses privileged same-model view with RL plus dense distillation for code or formal reasoning. `privileged-context` `RL`<br>
  <sub>Yifeng Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.04036) · [pdf](https://arxiv.org/pdf/2606.04036) · [code](https://github.com/lauyikfung/SDPG)</sub>
- **⭐ Self-Distilled RLVR** — Uses privileged same-model view with RL plus dense distillation for reasoning or general LLM. `privileged-context` `RL`<br>
  <sub>Chenxu Yang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.03128) · [pdf](https://arxiv.org/pdf/2604.03128)</sub>
- **Self-Distillation as a Performance Recovery Mechanism for LLMs: Counteracting Compression and Catastrophic Forgetting** — Uses same-lineage or self-generated signal with representation matching for alignment or safety. `self-copy` `representation`<br>
  <sub>Chi Liu et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.15794) · [pdf](https://arxiv.org/pdf/2604.15794)</sub>
- **Self-Distillation for Multi-Token Prediction** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via paper-specific self-distillation objective. `internal-view` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.23911) · [pdf](https://arxiv.org/pdf/2603.23911)</sub>
- **Post-Training Probability Manifold Correction via Structured SVD Pruning and Self-Referential Distillation** — Uses same-lineage or self-generated signal with sequence or behavior matching for efficiency or compression. `self-generated` `self-training`<br>
  <sub>Aaron R. Flouro et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2602.00372) · [pdf](https://arxiv.org/pdf/2602.00372)</sub>
- **Semantic Voting: A Self-Evaluation-Free Approach for Efficient LLM Self-Improvement on Unverifiable Open-ended Tasks** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2509.23067) · [pdf](https://arxiv.org/pdf/2509.23067) · [OpenReview](https://openreview.net/forum?id=7AlPbFkcs3)</sub>
- **SDMPrune: Self-Distillation MLP Pruning for Efficient Large Language Models** — Self-teaching with same-model self copy, via representation or feature matching. `self-copy` `representation`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2506.11120) · [pdf](https://arxiv.org/pdf/2506.11120)</sub>
- **Matryoshka Re-Ranker: A Flexible Re-Ranking Architecture With Configurable Depth and Width** — Nested LLM reranker subnetworks learn from larger subarchitectures within the same model. `internal-view` `preference`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2501.16302) · [pdf](https://arxiv.org/pdf/2501.16302)</sub>
- **SeerAttention: Learning Intrinsic Sparse Attention in Your LLMs** — Dense attention from the LLM supervises its own learned sparse gating module. `privileged-context` `representation`<br>
  <sub>NeurIPS 2025 · [abs](https://arxiv.org/abs/2410.13276) · [pdf](https://arxiv.org/pdf/2410.13276) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/50e9dbc4ab68d94f15261ddc26c8ca2b-Abstract-Conference.html)</sub>

### Adaptation & Continual Learning

<sub>7 papers</sub>

- **⭐ Learning with Rare Success but Rich Feedback via Reflection-Enhanced Self-Distillation** — Uses self-revision or hindsight view with RL plus dense distillation for continual or knowledge. `privileged-context` `logit-KL`<br>
  <sub>Yuwei Zhang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.12741) · [pdf](https://arxiv.org/pdf/2605.12741)</sub>
- **Denser $\neq$ Better: Limits of On-Policy Self-Distillation for Continual Post-Training** — Uses same-lineage or self-generated signal with RL plus dense distillation for code or formal reasoning. `self-copy` `logit-KL`<br>
  <sub>Meng Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.01763) · [pdf](https://arxiv.org/pdf/2607.01763) · [code](https://github.com/Moenupa/SDPO-CL)</sub>
- **On-Policy Replay for Continual Supervised Fine-Tuning** — Self-teaching with same model's generated data or an earlier checkpoint, via sequence imitation or self-training. `frozen/earlier` `self-training`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.29495) · [pdf](https://arxiv.org/pdf/2605.29495)</sub>
- **IRIS: Interpolative Rényi Iterative Self-play for Large Language Model Fine-Tuning** — Iterative self-play fine-tuning is an explicit in-scope earlier-policy teaching loop. `frozen/earlier` `self-training`<br>
  <sub>Wenjie Liao et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2604.20933) · [pdf](https://arxiv.org/pdf/2604.20933)</sub>
- **Self-Distillation Enables Continual Learning** — A demonstration-conditioned copy is the teacher for an unconditioned copy on on-policy samples, reducing forgetting during continual learning. It is a close supervised sibling of SDPO and OPSD. `self-copy` `self-training`<br>
  <sub>Idan Shenfeld et al. · ICML 2026 · [abs](https://arxiv.org/abs/2601.19897) · [pdf](https://arxiv.org/pdf/2601.19897) · [OpenReview](https://openreview.net/forum?id=HlWA3V6iKF) · [ICML](https://icml.cc/virtual/2026/poster/61434) · [code](https://github.com/idanshen/Self-Distillation)</sub>
- **Minifinetuning: Low-Data Generation Domain Adaptation through Corrective Self-Distillation** — A language model's own historical behavior provides corrective self-distillation during low-data adaptation. `frozen/earlier` `self-training`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2506.15702) · [pdf](https://arxiv.org/pdf/2506.15702)</sub>
- **Efficient Knowledge Injection in LLMs via Self-Distillation** — Explicit prompt self-distillation into an LLM for factual knowledge injection. `self-copy` `self-training`<br>
  <sub>Kalle Kujanpää et al. · arXiv 2024 · [abs](https://arxiv.org/abs/2412.14964) · [pdf](https://arxiv.org/pdf/2412.14964) · [code](https://github.com/kallekku/prompt-distillation)</sub>

### General Language Modeling

<sub>27 papers</sub>

- **A Predictive Law for On-Policy Self-Distillation From World Feedback** — Uses same-lineage or self-generated signal with RL plus dense distillation for reasoning or general LLM. `self-copy` `self-distill`<br>
  <sub>Tommy He et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.30070) · [pdf](https://arxiv.org/pdf/2605.30070)</sub>
- **From Fact Overwriting to Knowledge Evolution: Causal Editing via On-Policy Self-Distillation** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.28303) · [pdf](https://arxiv.org/pdf/2605.28303)</sub>
- **Found in Conversation: LLMs Teach Themselves to Close the Multi-Turn Gap** — Uses same-lineage or self-generated signal with sequence or behavior matching for agentic or interactive. `self-copy` `self-distill`<br>
  <sub>Tianlang Chen et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.24432) · [pdf](https://arxiv.org/pdf/2605.24432)</sub>
- **MIPIC: Matryoshka Representation Learning via Self-Distilled Intra-Relational and Progressive Information Chaining** — Self-teaching with full model supervising an altered view, subnetwork, or latent path of itself, via token or logit distribution matching. `internal-view` `representation`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.24374) · [pdf](https://arxiv.org/pdf/2604.24374)</sub>
- **Online Experiential Learning for Language Models** — Consolidates the model own deployment experience through on-policy context distillation. `self-generated` `trajectory`<br>
  <sub>Tianzhu Ye et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.16856) · [pdf](https://arxiv.org/pdf/2603.16856) · [code](https://github.com/microsoft/LMOps/tree/main/oel) · [code](https://github.com/microsoft/LMOps)</sub>
- **R-Diverse: Mitigating Diversity Illusion in Self-Play LLM Training** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICML 2026 · [abs](https://arxiv.org/abs/2602.13103) · [pdf](https://arxiv.org/pdf/2602.13103) · [ICML](https://icml.cc/virtual/2026/papers.html?filter=titles)</sub>
- **Compositional Steering of Large Language Models with Steering Tokens** — Self-teaching with same-model self copy, via paper-specific self-distillation objective. `self-copy` `self-distill`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2601.05062) · [pdf](https://arxiv.org/pdf/2601.05062)</sub>
- **SelFusion: Self-distillation for Diffusion Language Models** — A diffusion LM distills predictions across its own denoising or generation conditions. `self-generated` `logit-KL`<br>
  <sub>ACL 2026 · [ACL](https://aclanthology.org/2026.acl-long.1008/)</sub>
- **ConsistRM: Improving Generative Reward Models via Consistency-Aware Self-Training** — A generative reward model trains on its own cross-view consistent judgments. `self-generated` `self-training`<br>
  <sub>ACL 2026 · [ACL](https://aclanthology.org/2026.acl-long.1830/)</sub>
- **SPACE: Noise Contrastive Estimation Stabilizes Self-Play Fine-Tuning for Large Language Models** — A contrastive objective corrects instability and collapse in iterative self-play fine-tuning. `frozen/earlier` `self-training`<br>
  <sub>NeurIPS 2025 · [abs](https://arxiv.org/abs/2512.07175) · [pdf](https://arxiv.org/pdf/2512.07175) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/5692c7dbc4abcaa50f9ce609819212e5-Abstract-Conference.html)</sub>
- **RESTRAIN: From Spurious Votes to Signals -- Self-Driven RL with Self-Penalization** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2510.02172) · [pdf](https://arxiv.org/pdf/2510.02172) · [ICLR](https://iclr.cc/virtual/2026/papers.html?filter=titles)</sub>
- **LaSeR: Reinforcement Learning with Last-Token Self-Rewarding** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `RL`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2510.14943) · [pdf](https://arxiv.org/pdf/2510.14943) · [ICLR](https://iclr.cc/virtual/2026/papers.html?filter=titles)</sub>
- **SPELL: Self-Play Reinforcement Learning for Evolving Long-Context Language Models** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `RL`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2509.23863) · [pdf](https://arxiv.org/pdf/2509.23863) · [ICLR](https://iclr.cc/virtual/2026/papers.html?filter=titles)</sub>
- **Temporal Self-Rewarding Language Models: Decoupling Chosen-Rejected via Past-Future** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICML 2026 · [abs](https://arxiv.org/abs/2508.06026) · [pdf](https://arxiv.org/pdf/2508.06026) · [ICML](https://icml.cc/virtual/2026/papers.html?filter=titles)</sub>
- **A Stitch in Time Saves Nine: Proactive Self-Refinement for Language Models** — Officially accepted 2026 same-model self-play, self-reward, privileged-view, own-data, or self-refinement method. `privileged-context` `self-distill`<br>
  <sub>ICLR 2026 · [abs](https://arxiv.org/abs/2508.12903) · [pdf](https://arxiv.org/pdf/2508.12903) · [ICLR](https://iclr.cc/virtual/2026/papers.html?filter=titles)</sub>
- **Self-Improving Transformers Overcome Easy-to-Hard and Length Generalization Challenges** — Iterative correct-sample filtering lets a transformer train on its own solutions to progressively harder instances. Own solutions, curriculum, length generalization. `self-generated` `self-distill`<br>
  <sub>ICML 2025 · [abs](https://arxiv.org/abs/2502.01612) · [pdf](https://arxiv.org/pdf/2502.01612) · [ICML](https://proceedings.mlr.press/v267/lee25d.html)</sub>
- **S2R: Teaching LLMs to Self-verify and Self-correct via Reinforcement Learning** — RL trains the same LLM to verify and revise its initial answer. `self-generated` `RL`<br>
  <sub>ACL 2025 · [abs](https://arxiv.org/abs/2502.12853) · [pdf](https://arxiv.org/pdf/2502.12853) · [ACL](https://aclanthology.org/2025.acl-long.1104/)</sub>
- **SeRL: Self-play Reinforcement Learning for Large Language Models with Limited Data** — A policy self-plays to expand limited seed data and learns from the resulting rewards. `frozen/earlier` `RL`<br>
  <sub>NeurIPS 2025 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/95c2cbe23fb6d28a4ae908aa7f3de5bf-Abstract-Conference.html)</sub>
- **Latent Principle Discovery for Language Model Self-Improvement** — The LM mines latent principles from itself and repeatedly trains itself to invoke them for correction. `self-generated` `self-distill`<br>
  <sub>NeurIPS 2025 · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2025/hash/ed967b37f63bb22abc12e436c444531b-Abstract-Conference.html)</sub>
- **Fixing Distribution Shifts of LLM Self-Critique via On-Policy Self-Play Training** — Explicitly trains self-critique on current-policy trajectories, making it a direct conceptual neighbor of OPSD. `frozen/earlier` `logit-KL`<br>
  <sub>ACL 2025 · [ACL](https://aclanthology.org/2025.acl-long.865/)</sub>
- **ALMA: Alignment with Minimal Annotation** — Self-teaching with same model's generated data or an earlier checkpoint, via sequence imitation or self-training. `frozen/earlier` `self-training`<br>
  <sub>arXiv 2024 · [abs](https://arxiv.org/abs/2412.04305) · [pdf](https://arxiv.org/pdf/2412.04305)</sub>
- **GRATH: Gradual Self-Truthifying for Large Language Models** — The LM labels unlabeled text with its own truth judgments and iteratively trains on selected generations. Self-labeling, factuality. `self-generated` `self-distill`<br>
  <sub>ICML 2024 · [abs](https://arxiv.org/abs/2401.12292) · [pdf](https://arxiv.org/pdf/2401.12292) · [ICML](https://proceedings.mlr.press/v235/chen24aj.html)</sub>
- **Self-Improving for Zero-Shot Named Entity Recognition with Large Language Models** — Same frozen LLM annotates an unlabeled corpus and retrieves reliable annotations as ICL demonstrations. `self-generated` `self-distill`<br>
  <sub>NAACL 2024 · [abs](https://arxiv.org/abs/2311.08921) · [pdf](https://arxiv.org/pdf/2311.08921) · [NAACL](https://aclanthology.org/2024.naacl-short.49/)</sub>
- **Teaching Language Models to Self-Improve through Interactive Demonstrations** — Demonstration-conditioned behavior supplies training signals for later unassisted correction. `privileged-context` `self-distill`<br>
  <sub>NAACL 2024 · [abs](https://arxiv.org/abs/2310.13522) · [pdf](https://arxiv.org/pdf/2310.13522) · [NAACL](https://aclanthology.org/2024.naacl-long.287/)</sub>
- **Self-Refine: Iterative Refinement with Self-Feedback** — Canonical inference-time loop in which one LLM produces feedback and revises its own output. It is the main antecedent for reflection and test-time branches. `self-generated` `self-distill`<br>
  <sub>NeurIPS 2023 · [abs](https://arxiv.org/abs/2303.17651) · [pdf](https://arxiv.org/pdf/2303.17651) · [NeurIPS](https://proceedings.neurips.cc/paper_files/paper/2023/hash/91edff07232fb1b55a505a9e9f6c0ff3-Abstract-Conference.html)</sub>
- **Self-Instruct: Aligning Language Models with Self-Generated Instructions** — Include as an early self-generated-data method, with a caveat that the generation model and final student configuration are not always the identical checkpoint. `self-generated` `self-distill`<br>
  <sub>ACL 2023 · [ACL](https://aclanthology.org/2023.acl-long.754/)</sub>
- **Large Language Models Can Self-Improve** — Same LLM creates high-confidence demonstrations and reuses them by in-context learning. `self-generated` `self-distill`<br>
  <sub>EMNLP 2023 · [EMNLP](https://aclanthology.org/2023.emnlp-main.67/)</sub>

## Background & Adjacent Work

Foundational and adjacent papers included for context: classic pre-2023 self-distillation, external-teacher on-policy distillation, self-correction benchmarks, and self-play. These are **not** counted in the core self-distillation set but are cited as background in the survey.

- **EasyOPD: An Easy-to-use On-Policy Distillation Framework for Large Language Models** — Implementation framework spanning both external-teacher OPD and same-model OPSD. `self-copy` `self-distill` `context`<br>
  <sub>Jie Sun et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.11012) · [pdf](https://arxiv.org/pdf/2607.11012) · [code](https://github.com/lds-ustc/EasyOPD) · [code](https://github.com/verl-project/verl)</sub>
- **TurnOPD: Making On-Policy Distillation Turn-Aware for Efficient Long-Horizon Agent Training** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2607.05804) · [pdf](https://arxiv.org/pdf/2607.05804)</sub>
- **⭐ Weak-to-Strong Generalization via Direct On-Policy Distillation** — Required weak-to-strong comparison: the teacher is a smaller external model, although the policy-shift objective is directly relevant. `self-generated` `self-distill` `boundary`<br>
  <sub>Shiyuan Feng et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.05394) · [pdf](https://arxiv.org/pdf/2607.05394)</sub>
- **Multi-Turn On-Policy Distillation with Prefix Replay** — Generic multi-turn OPD with an unspecified teacher-student pair. `self-generated` `self-training` `boundary`<br>
  <sub>Baohao Liao et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2607.04763) · [pdf](https://arxiv.org/pdf/2607.04763)</sub>
- **ROAD-VLA: Robust Online Adaptation via Self-Distillation for Vision-Language-Action Models** — Clear proximal self-teaching mechanism on a robotic vision-language-action policy, adjacent to the named VLM core. `self-generated` `logit-KL` `boundary`<br>
  <sub>Kejing Wang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.25800) · [pdf](https://arxiv.org/pdf/2606.25800)</sub>
- **FORCE: Efficient VLA Reinforcement Fine-Tuning via Value-Calibrated Warm-up and Self-Distillation** — The method targets robotic vision-language-action fine-tuning, so it remains a scope boundary until VLA inclusion is approved. `self-copy` `RL` `boundary`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.26006) · [pdf](https://arxiv.org/pdf/2606.26006)</sub>
- **On the Position Bias of On-Policy Distillation** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.22600) · [pdf](https://arxiv.org/pdf/2606.22600)</sub>
- **Semi-Supervised Vision-Language-Action Model** — The self-distilled teacher-student system is a robotic vision-language-action model, an adjacent deployment class. `self-copy` `trajectory` `boundary`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.21493) · [pdf](https://arxiv.org/pdf/2606.21493)</sub>
- **World Model Self-Distillation: Training World Models to Solve General Tasks** — A video generator is distilled from a privileged demonstrator while a separate VLM creates tasks and rewards, leaving both scope and teacher identity mixed. `self-copy` `trajectory` `boundary`<br>
  <sub>Sebastian Stapf et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.12072) · [pdf](https://arxiv.org/pdf/2606.12072) · [code](https://github.com/sebastian-stapf/world-model-self-distillation)</sub>
- **Reinforcement Learning from Rich Feedback with Distributional DAgger** — Distributional DAgger assumes access to an expert distribution. `self-copy` `RL` `context`<br>
  <sub>Rishabh Agrawal et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2606.05152) · [pdf](https://arxiv.org/pdf/2606.05152) · [code](https://github.com/rishabh-1086/distIL)</sub>
- **Sandboxed Coding Agents are Competitive Omni-modal Task Solvers** — Self-distilled skill injection is only one auxiliary experiment in a broader coding-agent and benchmark paper. `self-copy` `self-distill` `boundary`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2606.00579) · [pdf](https://arxiv.org/pdf/2606.00579)</sub>
- **Learning from Language Feedback via Variational Policy Distillation** — Teacher and student are separately optimized policies and feedback may come from a stronger external LLM. `self-copy` `logit-KL` `context`<br>
  <sub>Yang Li et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.15113) · [pdf](https://arxiv.org/pdf/2605.15113)</sub>
- **Distribution Corrected Offline Data Distillation for Large Language Models** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `self-distill` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.14071) · [pdf](https://arxiv.org/pdf/2605.14071)</sub>
- **Learning to Foresee: Unveiling the Unlocking Efficiency of On-Policy Distillation** — Generic OPD efficiency analysis, not specifically a same-model method. `self-generated` `self-training` `boundary`<br>
  <sub>Yuchen Cai et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.11739) · [pdf](https://arxiv.org/pdf/2605.11739) · [code](https://github.com/caiyuchen-ustc/EffOPD)</sub>
- **Cornerstones or Stumbling Blocks? Deciphering the Rock Tokens in On-Policy Distillation** — Generic OPD diagnostic, not specifically a same-model method. `self-generated` `self-distill` `boundary`<br>
  <sub>Yuxuan Jiang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.09253) · [pdf](https://arxiv.org/pdf/2605.09253) · [code](https://github.com/YuxuanJiang1/Rock-Token)</sub>
- **SOD: Step-wise On-policy Distillation for Small Language Model Agents** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2605.07725) · [pdf](https://arxiv.org/pdf/2605.07725)</sub>
- **KL for a KL: On-Policy Distillation with Control Variate Baseline** — Generic OPD variance-reduction method allowing external teachers. `self-generated` `logit-KL` `boundary`<br>
  <sub>Minjae Oh et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2605.07865) · [pdf](https://arxiv.org/pdf/2605.07865)</sub>
- **TCOD: Exploring Temporal Curriculum in On-Policy Distillation for Multi-turn Autonomous Agents** — Uses separate teacher-student on-policy distillation for agents, so it is contextual rather than core. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.24005) · [pdf](https://arxiv.org/pdf/2604.24005)</sub>
- **Qwen3.5-Omni Technical Report** — System report where privileged-input self-distillation is one component. `self-generated` `self-training` `boundary`<br>
  <sub>Qwen Team · arXiv 2026 · [abs](https://arxiv.org/abs/2604.15804) · [pdf](https://arxiv.org/pdf/2604.15804)</sub>
- **Rethinking On-Policy Distillation of Large Language Models: Phenomenology, Mechanism, and Recipe** — Systematic external-teacher on-policy distillation study needed for comparison, not a core self-distillation method. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.13016) · [pdf](https://arxiv.org/pdf/2604.13016)</sub>
- **On-Policy Distillation of Language Models for Autonomous Vehicle Motion Planning** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.07944) · [pdf](https://arxiv.org/pdf/2604.07944)</sub>
- **SnapFlow: One-Step Action Generation for Flow-Matching VLAs via Progressive Self-Distillation** — The self-teaching mechanism is clear, but the deployed model is a robotic vision-language-action policy. `self-copy` `representation` `boundary`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2604.05656) · [pdf](https://arxiv.org/pdf/2604.05656)</sub>
- **Revisiting On-Policy Distillation: Empirical Failure Modes and Simple Fixes** — Studies external-teacher on-policy distillation failure modes and is a necessary technical baseline, not a core self-distillation method. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.25562) · [pdf](https://arxiv.org/pdf/2603.25562)</sub>
- **NoOVD: Novel Category Discovery and Embedding for Open-Vocabulary Object Detection** — A frozen VLM transfers knowledge to a separate open-vocabulary detector, which is ordinary teacher-student distillation. `frozen/earlier` `representation` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.21069) · [pdf](https://arxiv.org/pdf/2603.21069)</sub>
- **Nemotron-Cascade 2: Post-Training LLMs with Cascade RL and Multi-Domain On-Policy Distillation** — The cascade uses industrial intermediate teachers whose same-lineage identity is not established. `self-copy` `self-training` `context`<br>
  <sub>Zhuolin Yang et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.19220) · [pdf](https://arxiv.org/pdf/2603.19220)</sub>
- **Scaling Reasoning Efficiently via Relaxed On-Policy Distillation** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.11137) · [pdf](https://arxiv.org/pdf/2603.11137)</sub>
- **Entropy-Aware On-Policy Distillation of Language Models** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `logit-KL` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.07079) · [pdf](https://arxiv.org/pdf/2603.07079)</sub>
- **X-OPD: Cross-Modal On-Policy Distillation for Capability Alignment in Speech LLMs** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `representation` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2603.24596) · [pdf](https://arxiv.org/pdf/2603.24596)</sub>
- **Surgical Post-Training: Proximal On-Policy Distillation for Reasoning with Knowledge Retention** — An external oracle performs the decisive trajectory rectification. `self-copy` `self-distill` `context`<br>
  <sub>Wenye Lin et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2603.01683) · [pdf](https://arxiv.org/pdf/2603.01683) · [code](https://github.com/Visual-AI/SPoT)</sub>
- **Fast and Effective On-policy Distillation from Reasoning Prefixes** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `self-distill` `context`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2602.15260) · [pdf](https://arxiv.org/pdf/2602.15260)</sub>
- **CORD: Bridging the Audio-Text Reasoning Gap via Weighted On-policy Cross-modal Distillation** — The same unified model uses text as an internal teacher for audio, but speech-language models fall outside the named LLM/VLM modality boundary. `internal-view` `representation` `boundary`<br>
  <sub>arXiv 2026 · [abs](https://arxiv.org/abs/2601.16547) · [pdf](https://arxiv.org/pdf/2601.16547)</sub>
- **MiMo-V2-Flash Technical Report** — Industrial multi-specialist teacher report with mixed same-lineage status. `self-generated` `self-distill` `boundary`<br>
  <sub>Xiaomi LLM-Core Team et al. · arXiv 2026 · [abs](https://arxiv.org/abs/2601.02780) · [pdf](https://arxiv.org/pdf/2601.02780) · [code](https://github.com/XiaomiMiMo/MiMo-V2-Flash)</sub>
- **Improving Region Representation Learning from Urban Imagery with Noisy Long-Caption Supervision** — The method is a task-specific urban image-text encoder trained with LLM captions and a momentum copy, making model scope borderline. `internal-view` `representation` `boundary`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2511.07062) · [pdf](https://arxiv.org/pdf/2511.07062)</sub>
- **Towards One-step Causal Video Generation via Adversarial Self-Distillation** — The paper self-distills a video generator across denoising depths, but the opened abstract does not establish a language-conditioned VLM. `self-copy` `logit-KL` `boundary`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2511.01419) · [pdf](https://arxiv.org/pdf/2511.01419)</sub>
- **From Reasoning LLMs to BERT: A Two-Stage Distillation Framework for Search Relevance** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `self-training` `context`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2510.11056) · [pdf](https://arxiv.org/pdf/2510.11056)</sub>
- **Calligrapher: Freestyle Text Image Customization** — The data generator combines the text-to-image model with a separate LLM, so same-model teacher identity is not cleanly isolated. `self-copy` `representation` `boundary`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2506.24123) · [pdf](https://arxiv.org/pdf/2506.24123)</sub>
- **Cartridges: Lightweight and general-purpose long context representations via self-study** — Self-study uses model-generated conversations, but it trains a compact KV-cache cartridge rather than the LLM parameters. `self-generated` `representation` `boundary`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2506.06266) · [pdf](https://arxiv.org/pdf/2506.06266)</sub>
- **LoftUp: Learning a Coordinate-Based Feature Upsampler for Vision Foundation Models** — Self-distillation constructs targets for a feature upsampler, not for the VLM itself. `self-copy` `representation` `boundary`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2504.14032) · [pdf](https://arxiv.org/pdf/2504.14032)</sub>
- **SD$^2$: Self-Distilled Sparse Drafters** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `self-distill` `context`<br>
  <sub>arXiv 2025 · [abs](https://arxiv.org/abs/2504.08838) · [pdf](https://arxiv.org/pdf/2504.08838)</sub>
- **MoSE: Hierarchical Self-Distillation Enhances Early Layer Embeddings** — Explicit cross-depth self-distillation in a 1B retrieval and classification encoder. `internal-view` `representation` `boundary`<br>
  <sub>Andrea Gurioli et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2503.03008) · [pdf](https://arxiv.org/pdf/2503.03008)</sub>
- **AlignDistil: Token-Level Language Model Alignment as Adaptive Policy Distillation** — The target combines separately trained alignment and reference teachers rather than a same-model teacher. `self-copy` `preference` `context`<br>
  <sub>Songming Zhang et al. · arXiv 2025 · [abs](https://arxiv.org/abs/2503.02832) · [pdf](https://arxiv.org/pdf/2503.02832) · [code](https://github.com/songmzhang/AlignDistil)</sub>
- **SuperCorrect: Advancing Small LLM Reasoning with Thought Template Distillation and Self-Correction** — Thought templates and correction traces come from a stronger external model. `self-copy` `logit-KL` `context`<br>
  <sub>ICLR 2025 · [abs](https://arxiv.org/abs/2410.09008) · [pdf](https://arxiv.org/pdf/2410.09008)</sub>
- **BioLORD-2023: Semantic Textual Representations Fusing LLM and Clinical Knowledge Graph Insights** — The learned object is a biomedical sentence encoder and the LLM is an upstream knowledge source, so this remains adjacent to the LLM/VLM core. `self-copy` `representation` `boundary`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2311.16075) · [pdf](https://arxiv.org/pdf/2311.16075)</sub>
- **Instructive Decoding** — Training-free same-model logit contrast between clean and noisy instruction contexts. `self-generated` `logit-KL` `boundary`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2311.00233) · [pdf](https://arxiv.org/pdf/2311.00233) · [ICLR](https://iclr.cc/virtual/2024/poster/18856)</sub>
- **UltraFeedback: Boosting Language Models with Scaled AI Feedback** — Feedback is supplied by external strong models. `self-copy` `self-distill` `context`<br>
  <sub>ICML 2024 · [abs](https://arxiv.org/abs/2310.01377) · [pdf](https://arxiv.org/pdf/2310.01377)</sub>
- **SelfCheck: Using LLMs to Zero-Shot Check Their Own Step-by-Step Reasoning** — Same-model checking without a persistent update or revision. `self-generated` `self-distill` `boundary`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2308.00436) · [pdf](https://arxiv.org/pdf/2308.00436) · [ICLR](https://iclr.cc/virtual/2024/poster/17775)</sub>
- **RLCD: Reinforcement Learning from Contrastive Distillation for Language Model Alignment** — Contrastive AI feedback does not form the same-policy teacher loop targeted here. `self-copy` `RL` `context`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2307.12950) · [pdf](https://arxiv.org/pdf/2307.12950)</sub>
- **On-Policy Distillation of Language Models: Learning from Self-Generated Mistakes** — The rollout is student generated, but a distinct teacher supplies the token distribution. `self-generated` `self-distill` `context`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2306.13649) · [pdf](https://arxiv.org/pdf/2306.13649)</sub>
- **Masking meets Supervision: A Strong Learning Alliance** — The self-distillation-like loss is a general masking regularizer evaluated across vision, CLIP, and BERT, rather than an LLM/VLM-centered method. `self-copy` `self-distill` `boundary`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2306.11339) · [pdf](https://arxiv.org/pdf/2306.11339)</sub>
- **MiniLLM: Knowledge Distillation of Large Language Models** — Separate large teacher and smaller student. `self-copy` `logit-KL` `context`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2306.08543) · [pdf](https://arxiv.org/pdf/2306.08543)</sub>
- **CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing** — The model revises itself, but external tools provide decisive evidence. `self-generated` `self-distill` `boundary`<br>
  <sub>ICLR 2024 · [abs](https://arxiv.org/abs/2305.11738) · [pdf](https://arxiv.org/pdf/2305.11738) · [ICLR](https://iclr.cc/virtual/2024/poster/18586)</sub>
- **Baize: An Open-Source Chat Model with Parameter-Efficient Tuning on Self-Chat Data** — The primary supervision comes from a distinct or multi-model teacher, so the paper is retained only as ordinary-distillation context. `self-copy` `self-distill` `context`<br>
  <sub>arXiv 2023 · [abs](https://arxiv.org/abs/2304.01196) · [pdf](https://arxiv.org/pdf/2304.01196)</sub>

## Statistics

**Core papers by year**

| Year | Papers |
|---|---|
| 2023 | 16 |
| 2024 | 44 |
| 2025 | 77 |
| 2026 | 224 |

**Core papers by domain**

| Domain | Papers |
|---|---|
| Reasoning, Math & Code | 96 |
| Agents, Tools & Interaction | 84 |
| Vision-Language & Multimodal | 108 |
| Safety, Alignment & Unlearning | 24 |
| Multilingual | 4 |
| Diffusion & Generative Models | 2 |
| Efficiency & Compression | 9 |
| Adaptation & Continual Learning | 7 |
| General Language Modeling | 27 |

**Core papers by peer-reviewed venue** (arXiv-only preprints not shown)

| Venue | Papers |
|---|---|
| ICLR | 32 |
| ICML | 17 |
| NeurIPS | 17 |
| ACL | 15 |
| CVPR | 9 |
| EMNLP | 6 |
| NAACL | 6 |
| ECCV | 3 |
| ICCV | 2 |

## Contributing

Contributions are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md). In short: a paper qualifies only if the teacher shares the learner's model lineage (same live model, frozen/EMA copy, earlier checkpoint, same-base prompted role, or the same model under privileged context), it targets an LLM or VLM, and it has a verifiable arXiv id / DOI / proceedings page. Add the record to `data/corpus.json` and run `python3 tools/generate_readme.py` to regenerate this file.

## Citation

If this list is useful, please cite the companion survey:

```bibtex
@article{heakl2026selfdistillation,
  title   = {Learning From Oneself: Self-Distillation for Large Language and Vision-Language Models},
  author  = {Heakl, Ahmed},
  journal = {Survey Manuscript in Preparation},
  year    = {2026}
}
```

## License

[![CC0](https://licensebuttons.net/p/zero/1.0/88x31.png)](LICENSE)

To the extent possible under law, the curators have waived all copyright and related or neighboring rights to this curated list (the metadata and its organization). Released under [CC0 1.0](LICENSE). The underlying papers remain under their respective authors' and publishers' rights.
