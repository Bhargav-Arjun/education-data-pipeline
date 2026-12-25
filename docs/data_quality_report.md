# Data Quality Report

## Cleaning steps
- Extra spaces removed
- Unfilled columns removed or set to NULL instead of empty strings
- Exact duplicates removed with Pandas drop_duplicates
- Semantic duplicate / search experiments with FAISS
- Held out 20% as test data first, then trained on 80%, to avoid contamination

## Example
Input example: 20,000 records
After duplicate removal: roughly 15,000-16,000 records

## Final dataset
1.5M records, processed batch-wise for fine-tuning.
