# Sample output format (not measured results)

Values are intentionally omitted until training runs on the downloaded dataset.

```json
{
  "accuracy": "<measured test accuracy>",
  "precision_weighted": "<measured weighted precision>",
  "recall_weighted": "<measured weighted recall>",
  "f1_weighted": "<measured weighted F1>",
  "best_params": "<GridSearchCV selected parameters>",
  "best_cv_f1_weighted": "<measured cross-validation score>"
}
```

Generated artifacts include models/plant_disease_model.joblib, reports/metrics.json, reports/confusion_matrix.png, reports/feature_importance.csv and images/class_distribution.png.
