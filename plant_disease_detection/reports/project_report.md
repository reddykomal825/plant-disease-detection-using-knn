# Project Report: Plant Disease Detection Using Machine Learning and Decision Tree Algorithm

## Abstract
This project explores supervised classification of plant leaf categories using a Decision Tree Classifier. Labelled leaf images are converted into colour and grayscale statistical features. A preprocessing pipeline handles missing values and categorical inputs. Stratified splitting and cross-validation support model selection. Evaluation includes accuracy, weighted precision, weighted recall, weighted F1 and a confusion matrix. Insert measured values from reports/metrics.json after running training; no score is assumed.

## Objectives
- Extract numerical features from labelled leaf images.
- Clean and inspect the feature dataset.
- Train and tune a Decision Tree classifier.
- Evaluate generalisation on held-out data.
- Present predictions and model information through Streamlit.

## Methodology
1. Download PlantVillage data and place class folders in dataset/raw/<class_name>/.
2. Run python extract_features.py.
3. Remove duplicate records and rows with missing labels.
4. Split features and target; fit preprocessing only on training folds.
5. Use stratified train/test split.
6. Use SelectFromModel and GridSearchCV with stratified cross-validation.
7. Evaluate once on held-out test data.
8. Save model and metrics; run the Streamlit app.

## Decision Tree
A Decision Tree recursively chooses feature thresholds that reduce impurity. Gini impurity is 1 - sum(p_i^2). Depth and minimum leaf-size constraints help control overfitting.

## Limitations
Global colour statistics lose spatial lesion information; lighting and backgrounds affect features. This educational prototype does not classify raw photos directly and is not a definitive plant-health diagnosis. Random splits may overestimate performance where near-duplicate images exist.

## Future work
Use grouped/source-aware evaluation, add robust texture descriptors, compare Random Forest and SVM, and build a separate CNN/transfer-learning image classifier.

## Viva topics
1. Supervised learning: learning from labelled examples.
2. Decision Tree: interpretable threshold-based classification.
3. Gini impurity: measure of class mixing.
4. Train/test split: estimate performance on unseen data.
5. Cross-validation: compare model settings over multiple folds.
6. Overfitting: fitting training data too closely.
7. Precision: correct predictions among predicted positives.
8. Recall: detected positives among actual positives.
9. F1: harmonic mean of precision and recall.
10. Data leakage: test/validation information influencing training.

## References
- Hughes and Salathé (2015), PlantVillage image repository, arXiv:1511.08060.
- Dataset distribution: https://www.kaggle.com/datasets/emmarex/plantdisease
- scikit-learn Decision Trees: https://scikit-learn.org/stable/modules/tree.html
