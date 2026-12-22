# Dataset fields and cleaning

Use UCI Online Retail: https://archive.ics.uci.edu/dataset/352/online+retail .

- InvoiceNo: basket identifier; cancelled invoices commonly start with C.
- StockCode: product key.
- Description: human-readable product label.
- Quantity: discard non-positive quantities for standard purchase baskets.
- InvoiceDate: optional time segmentation.
- CustomerID / Country: optional customer or geography analysis.

Cleaning:
1. Drop rows missing invoice or product identifier.
2. Exclude cancelled invoices.
3. Exclude zero/negative quantities; analyze returns separately if needed.
4. Normalize case and whitespace.
5. Group unique products per invoice; repeated invoice lines must not inflate basket support.
6. Exclude postage/fees and non-product adjustments where appropriate.
7. Keep raw source data outside Git; commit scripts and non-sensitive aggregate outputs only.

Output: one record per invoice, with a sorted unique list of product identifiers/descriptions.
