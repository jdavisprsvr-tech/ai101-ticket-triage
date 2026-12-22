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


## Chained Router Evaluation

| Version | Training Accuracy | Held-out Accuracy |
|---|---|---|
| Original router | 56/240 (23.33%) | 13/60 (21.67%) |
| router-chained | 59/240 (24.58%) | 14/60 (23.33%) |
| Majority baseline | 80/240 (33.33%) | 20/60 (33.33%) |

## Interpretation

The updated router correctly classified three additional training
tickets and one additional held-out ticket. Training misses
decreased from 184 to 181.

Although accuracy improved, the router still performs below
the majority baseline. The updated router now uses chained
rules and intermediate facts to classify failed payments.

No held-out tickets were examined to modify the rules.