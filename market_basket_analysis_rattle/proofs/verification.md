# Rattle / AnTT verification checklist

## Status
Not yet compiled or formally verified. No proof-verification claim is made in this repository.

## Contract target
src/core.rt expresses a minimum-support predicate with integer cross multiplication. The toolchain must prove the returned Boolean matches its contract and that arithmetic is safe under the stated preconditions.

## Workflow
1. Install the exact current toolchain from https://github.com/anthropics/rattle .
2. Run the incremental Bazel development target.
3. Copy exact open-goal names and facts from compiler output; never guess generated names.
4. Add invariants/proof terms only after inspecting those goals.
5. Run a normal Bazel build; a .dev run alone is not a proof verdict.
6. Run tests and retain logs and toolchain version.

Properties to prove as the miner grows:
- normalization is idempotent and sorted/unique;
- support count is in [0, transaction_count];
- candidate pruning follows downward closure;
- emitted rule sides are non-empty, disjoint and union to the itemset;
- antecedent support is non-zero;
- threshold arithmetic cannot overflow;
- transaction permutation leaves support counts unchanged.

Never weaken contracts or add unproved axioms merely to obtain a passing build.
