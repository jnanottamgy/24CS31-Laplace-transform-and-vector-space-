# 24CS31 — Laplace Transforms & Vector Space

Working repository for **24CS31 (CS31)**, a III-semester Basic Science Course in the
B.E. Computer Science and Engineering programme at Ramaiah Institute of Technology (MSRIT),
Batch 2024, Academic Year 2025–2026.

## Contents

| Path | What it is |
|---|---|
| [`SYLLABUS.md`](SYLLABUS.md) | Structured reference for 24CS31 — units, COs, assessment split, books, resource links |
| [`syllabus/`](syllabus/) | Official curriculum PDF (CSE III & IV semester, Batch 2024) |
| [`prediction/24CS31_Answer_Book.pdf`](prediction/24CS31_Answer_Book.pdf) | **Answer book** — 165 pages: every question in the prediction sheet (all 36 cards plus their past-paper variants, 96 questions), unit-wise and tier-wise, each with unit, section and marks, a step-marking scheme, a full worked answer, and a green/amber/red flag for how much calculus it needs. Opens with a calculus-from-zero primer and a matrix toolkit |
| [`prediction/24CS31_LOCK_VeryHigh_Answers.pdf`](prediction/24CS31_LOCK_VeryHigh_Answers.pdf) | **LOCK & Very-high answers** — 151 pages: only the 26 topics the prediction sheet's frequency table rates LOCK (set in all 4 papers, 19 topics) or Very high (3 of 4, 7 topics), unit-wise, with every past-paper version answered (79 questions), the marks each topic comes for (current pattern and 2023), the marks of every question in every paper, marking schemes and calculus flags |
| [`prediction/answer_book/`](prediction/answer_book/) | Generators: `python3 prediction/answer_book/build.py` (answer book) and `build_lock.py` (LOCK & Very-high edition), HTML → PDF via headless Chromium |
| [`prediction/24CS31_Worked_Solutions.pdf`](prediction/24CS31_Worked_Solutions.pdf) | **Worked solutions** — all 16 predicted questions solved step by step, with the formulas used, why each method works, a verification, and the common mistakes |
| [`prediction/24CS31_3Hour_Plan_SIMPLE.pdf`](prediction/24CS31_3Hour_Plan_SIMPLE.pdf) | **3-hour plan, plain version** — the study order, then one page per unit: which question to answer and how to do each part |
| [`prediction/24CS31_3Hour_HailMary.pdf`](prediction/24CS31_3Hour_HailMary.pdf) | **3-hour triage sheet** — 12 steps greedy-ordered by worst-case marks per minute, calculus cut except verbatim repeats, with worked answers |
| [`prediction/24CS31_LastMinute_Cram_Sheet.pdf`](prediction/24CS31_LastMinute_Cram_Sheet.pdf) | **Last-minute cram sheet** — 3 pages: the predicted questions per unit, with section, marks and frequency |
| [`prediction/24CS31_Prediction_Sheet.pdf`](prediction/24CS31_Prediction_Sheet.pdf) | Full **SEE prediction sheet** — 22 pages: paper pattern, frequency analysis, section-pairing laws, tiered predictions, exam-hall decision card |
| [`prediction/pyqs/`](prediction/pyqs/) | The four distinct previous question papers the prediction is built from |
| [`prediction/coverage_audit.py`](prediction/coverage_audit.py) | Tags all 111 part-slots of the four papers by topic and computes cram-sheet coverage and the worst-case floor |
| [`prediction/build_sheet.py`](prediction/build_sheet.py), [`build_cram.py`](prediction/build_cram.py) | Generators for the two sheets (HTML → PDF) |

## Course at a glance

- **Credits:** 2:1:0 (3 total) · **Contact hours:** 30L + 30T + 30S
- **Pre-requisites:** Calculus and Basics of Linear Algebra
- **Assessment:** CIE 50 (tests 30 + quiz 10 + assignment 10) · SEE 100

**Units**

1. Laplace Transforms
2. Application of Laplace Transforms
3. Vector Space and Linear Transformation
4. Orthogonal Projections
5. Applications of Eigenvalue Decomposition

See [`SYLLABUS.md`](SYLLABUS.md) for the full breakdown.
