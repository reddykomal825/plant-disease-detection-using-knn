# Apriori and association-rule specification

For transaction database D with N baskets:
- support_count(X) = number of baskets containing every item in X.
- support(X) = support_count(X) / N.
- confidence(A → B) = support(A ∪ B) / support(A).
- lift(A → B) = confidence(A → B) / support(B).

A and B must be non-empty and disjoint. Lift above 1 indicates positive co-occurrence relative to independence; it does not prove causation.

## Apriori
1. Count singleton items and retain those meeting minimum support.
2. Join sorted frequent (k-1)-itemsets sharing their first k-2 items.
3. Prune candidate C if any non-empty (k-1)-subset is not frequent.
4. Count candidates across baskets; retain those meeting minimum support.
5. Stop when no candidates remain or a configured maximum size is reached.
6. For every frequent itemset F of size >= 2, enumerate non-empty proper antecedents A; set B = F \ A and emit A → B if confidence passes the threshold.

## Downward-closure property
If X is frequent, every non-empty subset of X is frequent. Thus any candidate with an infrequent subset cannot itself be frequent and can be pruned.

## Numeric correctness
Keep support counts as integers. Represent support/confidence thresholds in basis points (10,000 = 100%). Compare cross-products instead of rounded floating-point ratios. Use checked or widened multiplication and reject zero denominators.

## Performance
Naive candidate counting can be expensive. For larger datasets consider hash-tree candidate lookup, vertical transaction-ID sets, or FP-Growth.
