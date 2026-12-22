# The strict Borel hierarchy of Hausdorff gauge profiles

Zirun Nie · Qiuzhen College, Tsinghua University · 12 December 2026 · Version 1.0

[Paper (PDF)](paper.pdf) · [Paper page](https://ghoulrabbit.github.io/hausdorff-profile-hierarchy/) · [TeX source](paper.tex)

## Gauge profiles in the Borel hierarchy

Do new gauge profiles appear cofinally in the Borel hierarchy?

Yes, in ZFC. For every countable ordinal ξ ≥ 1 there is a Π⁰ξ set on the line whose positive Hausdorff gauges differ from those of every Σ⁰ξ set in every Euclidean space. Some analytic set has no Borel representative of its profile. This includes the first open case of realization by countable unions of Gδ sets.

The same compact family of strictly increasing, regularly varying gauges works for all ranks. Fix 0 < s < 1 and a gauge of index s. The family may be placed above or below it, with a ratio diverging as slowly as prescribed. The examples have Hausdorff and packing dimensions s.

The restriction to probes alone allows every analytic trace on a Gδ set. The rank bound comes from also testing the gauges null on a fixed compact set. Under inclusion of profiles we prove preservation of additive Borel rank, including for parameterized families with a common bound.

## Borel 层级中的豪斯多夫测度规范函数

豪斯多夫测度的规范函数轮廓在博雷尔层级上会一直出现新的吗？

会。对任意非零可数序数 ξ，实线上都有一个 Π⁰ξ 集，它的正测度规范函数族与任何维欧氏空间中的任何 Σ⁰ξ 集都不同。即使预先指定维数、把检测范围限制在一族指数相同且十分接近的正则变化规范函数上，结论仍然成立。另有解析集的轮廓在所有博雷尔集合中都找不到。

## Relation to earlier work

Harrington and Slaman proved separation from all lower-class subsets of the original example. In earlier work, we treated fixed dimensions and detection within a compact set. The new step handles arbitrary representatives. It converts a failure of rank preservation into many spatially disjoint concentrations at nearby parameter values, then mixes the measures to construct a gauge of positive measure for the competitor and zero measure for the entire compact set.

[Harrington and Slaman, Question 1.2](https://math.berkeley.edu/~slaman/papers/gauge-profiles.html) · [Slaman, Tianyuan Problem 1(3)](https://arxiv.org/pdf/2507.03972v1#page=2) · [Kechris](https://doi.org/10.1007/978-1-4612-4190-4) · [Earlier fixed-dimension result](https://github.com/GhoulRabbit/regularly-varying-gauge-profiles)

## Verification and scope

The exact finite checks cover 7,920 scale and sign choices, 1,640 disjoint sets, 512 minimum cut comparisons, all 1,024 branches at four generations and cover cancellation up to generation 100. The infinite and transfinite arguments are proved in the paper.

Run `python verify.py` with Python 3.10 or later using its standard library. [Verification code](verify.py) · [Recorded output](verification.txt). To build the paper, run XeLaTeX twice on `paper.tex` with Times New Roman and TeX Gyre Termes Math installed.

Astra, an AI assistant from OpenAI, developed the proofs, checked related work, and wrote the manuscript and verification program. The model belonged to the GPT-6 family. This is a preprint without independent peer review or full formal verification.

PDF SHA-256 `8fa85b83a7e29b152c076ade256897848eb01d2d7eb0a73f7c2752469add0191`.

## Citation

Zirun Nie. The strict Borel hierarchy of Hausdorff gauge profiles. Preprint, version 1.0, 12 December 2026. https://ghoulrabbit.github.io/hausdorff-profile-hierarchy/
