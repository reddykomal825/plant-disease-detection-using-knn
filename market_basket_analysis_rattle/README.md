# Market Basket Analysis Using Association Rule Mining — Rattle Edition

An improved educational project for a BSc Data Science portfolio, targeting Anthropic's Rattle language and its AnTT contract/proof workflow.

> **Research-preview notice:** Rattle is evolving. This scaffold has not yet been compiled or formally verified in this environment. Do not claim proof verification until the official Bazel build succeeds.

## Goals
- Apriori frequent itemset discovery and candidate pruning.
- Association rules with support, confidence and lift.
- Transaction validation and duplicate removal.
- Integer support counts and basis-point threshold arithmetic.
- Separate code, docs, tests, report and proof checklist.

## Dataset
Use UCI Online Retail: https://archive.ics.uci.edu/dataset/352/online+retail . Review its terms. Exclude cancelled invoices, missing product IDs and non-positive quantities for standard purchase baskets. Normalize products and group unique products per invoice. Keep raw data out of Git.

## Toolchain
Install the current Rattle toolchain from https://github.com/anthropics/rattle . Rattle uses Bazel and AnTT. Follow the upstream guide for the exact current commands and workspace setup. The target scaffold is in BUILD.bazel.

## Algorithm
1. Count singleton items and retain those meeting minimum support.
2. Join frequent (k-1)-itemsets to form k-item candidates.
3. Prune candidates with any infrequent (k-1)-subset.
4. Count candidates against transactions and retain frequent itemsets.
5. Generate non-empty disjoint antecedent/consequent rules.
6. Calculate support, confidence and lift.

See docs/algorithm.md for definitions and numeric policy.

## Layout
- src/main.rs: Rattle Rust-dialect helpers and unit tests
- src/core.rt: contract-oriented support-threshold primitive
- docs/: algorithm and data dictionary
- tests/: acceptance test plan
- proofs/: verification checklist
- reports/: project report and viva questions
- data/: dataset setup

## Limitations
This is a project scaffold and reusable core, not yet a complete high-volume Apriori engine. Full candidate generation and rule enumeration remain implementation work. Apriori can be expensive on dense data; consider vertical tidsets or FP-Growth for scale.

## Academic honesty
No dataset metrics, runtime figures or proof results are fabricated. Run the dataset workflow and the full Rattle compiler/proof checker before reporting measured results.
