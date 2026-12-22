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
