# Market Basket Analysis Using Association Rule Mining — Rattle Edition

Improved BSc Data Science project scaffold targeting Anthropic Rattle and AnTT. Rattle is a research preview. This scaffold has not yet been compiled or formally verified; do not claim proof verification until the official Bazel build succeeds.

Dataset: UCI Online Retail https://archive.ics.uci.edu/dataset/352/online+retail . Clean cancelled invoices, non-positive quantities, missing descriptions, and duplicate invoice lines. Group unique products by invoice. Do not commit raw data.

Method: Apriori frequent itemset mining, candidate join and subset pruning, support, confidence and lift. See docs/algorithm.md. Toolchain: https://github.com/anthropics/rattle .