# Router Evaluation Results

| Measurement | Correct / Total | Accuracy |
|---|---|---|
| Router training | 56/240 | 23.33% |
| Router held-out | 13/60 | 21.67% |
| Majority baseline training | 80/240 | 33.33% |
| Majority baseline held-out | 20/60 | 33.33% |

Majority category: technical

## Interpretation

The majority baseline outperformed my rule-based router on both training and held-out tickets. The low accuracy shows that my current rules need better keyword coverage and support for varied wording.

Error analysis and rule development were performed using training tickets only to avoid data leakage.