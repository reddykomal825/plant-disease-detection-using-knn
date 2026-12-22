# Test plan

Included unit tests cover normalization, basket-level support counting and basis-point conversion.

Required acceptance tests before release:
- Empty database: no division by zero; return an explicit empty result.
- Duplicate product lines: product counts once per invoice.
- Case and whitespace variants: normalize to one product.
- Support exactly at threshold: retain itemset.
- Support below threshold: reject itemset.
- Candidate with an infrequent subset: prune.
- Confidence exactly at threshold: emit rule.
- Zero antecedent support: reject rule safely.
- Multiplication overflow: checked error, never wrap.
- Rule partition: sides non-empty, disjoint, union equals itemset.
- Determinism: row-order permutation gives same sorted results.

Run tests and the full Rattle proof build with the current official toolchain before claiming a release.
