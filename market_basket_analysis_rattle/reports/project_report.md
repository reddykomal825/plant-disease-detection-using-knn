# Project Report: Market Basket Analysis Using Association Rule Mining with Rattle

## Abstract
Market Basket Analysis discovers products that tend to occur together in transaction records. This project specifies an Apriori workflow and association-rule metrics, targeting Anthropic's Rattle language and AnTT contract/proof system. It emphasizes deterministic transaction preparation, candidate pruning, integer threshold arithmetic and explicit proof obligations.

## Objectives
- Convert invoice data into transaction baskets.
- Mine frequent itemsets with minimum support.
- Generate rules using minimum confidence.
- Interpret lift without implying causation.
- State core properties as Rattle contracts and verify them with AnTT where supported.

## Methodology
Data cleaning → transaction normalization → singleton counting → candidate join/prune → frequent itemsets → rule generation → support/confidence/lift → interpretation.

## Evaluation
Record actual transaction count, unique product count, support and confidence thresholds, maximum itemset size, frequent-itemset count, rule count and runtime. Compare threshold settings and time periods. Do not fabricate results.

## Limitations
Apriori can generate many candidates. Product descriptions may be inconsistent. Association is not causation. Rattle is a research-preview toolchain; compilation and proof verification must be completed before making formal claims.

## Future work
Complete the full candidate-generation/rule-enumeration engine in Rattle; add vertical tidsets and FP-Growth comparison; build temporal/country segmentation; add a dashboard and reproducible benchmarks.

## Viva questions
1. Market Basket Analysis: finding co-occurrence patterns in transaction data.
2. Support: fraction/count of baskets containing an itemset.
3. Confidence: conditional frequency of consequent given antecedent.
4. Lift: confidence divided by consequent support.
5. Apriori: level-wise frequent itemset mining.
6. Downward closure: every subset of a frequent itemset is frequent.
7. Candidate pruning: discard itemsets that cannot be frequent.
8. Association vs causation: co-occurrence alone does not establish cause.
9. Transaction normalization: avoid duplicate and inconsistent product labels.
10. Rattle contracts: specify properties the compiler/proof checker can verify.
