# Build Failure Model Comparison

| Model / Features | Precision | Recall | False alarm rate |
|---|---:|---:|---:|
| Logistic regression / 3 features | 0.592 | 0.575 | 0.377 |
| Random forest / 3 features | 0.576 | 0.521 | 0.364 |
| Logistic regression / 5 features | 0.581 | 0.589 | 0.403 |
| Random forest / 5 features | 0.583 | 0.575 | 0.390 |

The saved model is **Random Forest** because it has the strongest precision + recall - false alarm score after adding the two features.
