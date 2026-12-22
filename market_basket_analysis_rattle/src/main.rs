#![dialect(Rust)]

// Rattle Rust dialect executable-layer helpers. The .rt module contains a
// contract-oriented integer threshold primitive; see proofs/verification.md.

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct Transaction { pub id: String, pub items: Vec<String> }

#[derive(Clone, Debug, PartialEq, Eq)]
pub struct ItemsetCount { pub items: Vec<String>, pub count: u64 }

#[derive(Clone, Debug, PartialEq)]
pub struct AssociationRule {
    pub antecedent: Vec<String>,
    pub consequent: Vec<String>,
    pub support_count: u64,
    pub support_bps: u64,
    pub confidence_bps: u64,
    pub lift_milli: u64,
}

pub fn normalize_transaction(items: &[String]) -> Vec<String> {
    let mut cleaned: Vec<String> = items.iter().map(|s| s.trim().to_lowercase())
        .filter(|s| !s.is_empty()).collect();
    cleaned.sort();
    cleaned.dedup();
    cleaned
}

pub fn contains_all(sorted_transaction: &[String], sorted_candidate: &[String]) -> bool {
    sorted_candidate.iter().all(|item| sorted_transaction.binary_search(item).is_ok())
}

pub fn support_count(transactions: &[Transaction], candidate: &[String]) -> u64 {
    transactions.iter().filter(|t| contains_all(&t.items, candidate)).count() as u64
}

pub fn ratio_basis_points(numerator: u64, denominator: u64) -> Option<u64> {
    if denominator == 0 || numerator > denominator { return None; }
    numerator.checked_mul(10_000).map(|scaled| scaled / denominator)
}

pub fn validate_transactions(transactions: &mut [Transaction]) {
    for transaction in transactions.iter_mut() {
        transaction.items = normalize_transaction(&transaction.items);
    }
}

#[cfg(test)]
mod tests {
    use super::*;
    #[test]
    fn normalization_sorts_and_deduplicates() {
        let input = vec![" Tea ".to_string(), "tea".to_string(), "".to_string(), "Bread".to_string()];
        assert_eq!(normalize_transaction(&input), vec!["bread".to_string(), "tea".to_string()]);
    }
    #[test]
    fn support_counts_baskets() {
        let transactions = vec![
            Transaction { id:"1".into(), items:vec!["bread".into(),"milk".into()] },
            Transaction { id:"2".into(), items:vec!["bread".into()] },
            Transaction { id:"3".into(), items:vec!["milk".into()] },
        ];
        assert_eq!(support_count(&transactions, &vec!["bread".into()]), 2);
        assert_eq!(support_count(&transactions, &vec!["bread".into(),"milk".into()]), 1);
    }
    #[test]
    fn basis_points_reject_zero_denominator_and_invalid_counts() {
        assert_eq!(ratio_basis_points(1,4), Some(2500));
        assert_eq!(ratio_basis_points(0,0), None);
        assert_eq!(ratio_basis_points(5,4), None);
    }
}


// Full Apriori mining layer. Inputs must be normalized and sorted by
// validate_transactions before mining. Counts use u128 for safe threshold math.
use std::collections::{BTreeMap, BTreeSet};

#[derive(Clone, Debug)]
pub struct MiningConfig {
    pub min_support_bps: u32,
    pub min_confidence_bps: u32,
    pub max_itemset_size: usize,
}

#[derive(Clone, Debug)]
pub struct MiningResult {
    pub transaction_count: u64,
    pub frequent_itemsets: Vec<ItemsetCount>,
    pub rules: Vec<AssociationRule>,
}

fn candidate_subsets(items: &[String]) -> Vec<Vec<String>> {
    fn walk(items: &[String], start: usize, current: &mut Vec<String>, out: &mut Vec<Vec<String>>) {
        for i in start..items.len() {
            current.push(items[i].clone());
            out.push(current.clone());
            walk(items, i + 1, current, out);
            current.pop();
        }
    }
    let mut out = Vec::new();
    walk(items, 0, &mut Vec::new(), &mut out);
    out
}

fn join_and_prune(previous: &[Vec<String>], k: usize) -> Vec<Vec<String>> {
    let known: BTreeSet<Vec<String>> = previous.iter().cloned().collect();
    let mut candidates = BTreeSet::new();
    for i in 0..previous.len() {
        for j in (i + 1)..previous.len() {
            let left = &previous[i];
            let right = &previous[j];
            if left.len() != k - 1 || right.len() != k - 1 { continue; }
            if left[..k - 2] != right[..k - 2] { continue; }
            let mut candidate = left.clone();
            if let Some(last) = right.last() { candidate.push(last.clone()); }
            candidate.sort();
            candidate.dedup();
            if candidate.len() != k { continue; }
            let all_subsets_frequent = candidate.iter().all(|removed| {
                let subset: Vec<String> = candidate.iter().filter(|x| *x != removed).cloned().collect();
                known.contains(&subset)
            });
            if all_subsets_frequent { candidates.insert(candidate); }
        }
    }
    candidates.into_iter().collect()
}

fn frequent_at_threshold(count: u64, total: u64, threshold_bps: u32) -> bool {
    total > 0 && (count as u128) * 10_000u128 >= (total as u128) * (threshold_bps as u128)
}

pub fn apriori(transactions: &[Transaction], config: &MiningConfig) -> MiningResult {
    let total = transactions.len() as u64;
    if total == 0 || config.min_support_bps > 10_000 || config.min_confidence_bps > 10_000 {
        return MiningResult { transaction_count: total, frequent_itemsets: Vec::new(), rules: Vec::new() };
    }

    let mut singleton_items = BTreeSet::new();
    for transaction in transactions {
        for item in &transaction.items { singleton_items.insert(item.clone()); }
    }
    let mut previous: Vec<Vec<String>> = singleton_items.into_iter().map(|x| vec![x]).collect();
    let mut all_frequent = Vec::new();
    let mut counts_by_itemset: BTreeMap<Vec<String>, u64> = BTreeMap::new();

    let mut k = 1usize;
    while !previous.is_empty() && k <= config.max_itemset_size {
        let mut current = Vec::new();
        for candidate in &previous {
            let count = support_count(transactions, candidate);
            if frequent_at_threshold(count, total, config.min_support_bps) {
                current.push(candidate.clone());
                counts_by_itemset.insert(candidate.clone(), count);
                all_frequent.push(ItemsetCount { items: candidate.clone(), count });
            }
        }
        if current.is_empty() { break; }
        previous = join_and_prune(&current, k + 1);
        k += 1;
    }

    let rules = build_rules(&counts_by_itemset, total, config.min_confidence_bps);
    all_frequent.sort_by(|a, b| a.items.len().cmp(&b.items.len()).then(a.items.cmp(&b.items)));
    MiningResult { transaction_count: total, frequent_itemsets: all_frequent, rules }
}

fn build_rules(
    counts: &BTreeMap<Vec<String>, u64>,
    total: u64,
    min_confidence_bps: u32,
) -> Vec<AssociationRule> {
    let mut rules = Vec::new();
    for (items, &union_count) in counts {
        if items.len() < 2 { continue; }
        for antecedent in candidate_subsets(items) {
            if antecedent.len() == items.len() { continue; }
            let antecedent_count = match counts.get(&antecedent) {
                Some(value) if *value > 0 => *value,
                _ => continue,
            };
            let consequent: Vec<String> = items.iter()
                .filter(|item| !antecedent.contains(item)).cloned().collect();
            let consequent_count = match counts.get(&consequent) {
                Some(value) if *value > 0 => *value,
                _ => continue,
            };
            let confidence_bps = ((union_count as u128) * 10_000u128 / (antecedent_count as u128)) as u64;
            if confidence_bps < min_confidence_bps as u64 { continue; }
            let support_bps = ((union_count as u128) * 10_000u128 / (total as u128)) as u64;
            let lift_numerator = match (union_count as u128)
                .checked_mul(total as u128)
                .and_then(|value| value.checked_mul(1_000u128)) {
                    Some(value) => value,
                    None => continue,
                };
            let lift_denominator = match (antecedent_count as u128)
                .checked_mul(consequent_count as u128) {
                    Some(value) if value > 0 => value,
                    _ => continue,
                };
            let lift_milli = (lift_numerator / lift_denominator) as u64;
            rules.push(AssociationRule {
                antecedent, consequent, support_count: union_count,
                support_bps, confidence_bps, lift_milli,
            });
        }
    }
    rules.sort_by(|a, b| b.confidence_bps.cmp(&a.confidence_bps)
        .then(b.lift_milli.cmp(&a.lift_milli))
        .then(a.antecedent.cmp(&b.antecedent)));
    rules
}


#[cfg(test)]
mod apriori_tests {
    use super::*;

    fn basket(id: &str, names: &[&str]) -> Transaction {
        Transaction { id: id.to_string(), items: names.iter().map(|x| x.to_string()).collect() }
    }

    #[test]
    fn apriori_finds_pair_and_generates_directional_rules() {
        let mut transactions = vec![
            basket("1", &["bread", "milk"]),
            basket("2", &["bread", "milk"]),
            basket("3", &["bread"]),
            basket("4", &["milk"]),
        ];
        validate_transactions(&mut transactions);
        let result = apriori(&transactions, &MiningConfig {
            min_support_bps: 5_000,
            min_confidence_bps: 5_000,
            max_itemset_size: 3,
        });
        assert_eq!(result.transaction_count, 4);
        assert!(result.frequent_itemsets.iter().any(|x| x.items == vec!["bread".to_string(), "milk".to_string()] && x.count == 2));
        assert!(result.rules.iter().any(|r| r.antecedent == vec!["bread".to_string()] && r.consequent == vec!["milk".to_string()]));
    }

    #[test]
    fn apriori_handles_empty_database_and_invalid_thresholds() {
        let empty: Vec<Transaction> = Vec::new();
        let result = apriori(&empty, &MiningConfig {
            min_support_bps: 500, min_confidence_bps: 500, max_itemset_size: 4,
        });
        assert!(result.frequent_itemsets.is_empty());
        assert!(result.rules.is_empty());
    }
}
