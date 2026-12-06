import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix, roc_auc_score
from sklearn.model_selection import train_test_split


BEFORE_FEATURES = ["files_changed", "lines_changed", "deps_updated"]
FEATURES = BEFORE_FEATURES + ["test_duration_trend", "author_recent_commits"]
df = pd.read_csv("ml/build_history.csv")


def evaluate(name, model, X_train, X_test, y_train, y_test):
    model.fit(X_train, y_train)
    pred = model.predict(X_test)
    tn, fp, fn, tp = confusion_matrix(y_test, pred).ravel()
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    false_alarm = fp / (fp + tn) if fp + tn else 0.0
    auc = roc_auc_score(y_test, model.predict_proba(X_test)[:, 1])
    print(
        f"{name:7s} precision={precision:.3f} recall={recall:.3f} "
        f"false_alarm_rate={false_alarm:.3f} roc_auc={auc:.3f}"
    )
    score = precision + recall - false_alarm
    return {
        "precision": precision,
        "recall": recall,
        "false_alarm": false_alarm,
        "roc_auc": auc,
    }, model, score


metrics = {}
for feature_set_name, selected_features in (
    ("before", BEFORE_FEATURES),
    ("after", FEATURES),
):
    X = df[selected_features]
    y = df["failed"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, stratify=y, random_state=42
    )
    candidates = {
        "logistic_regression": LogisticRegression(max_iter=5000),
        "random_forest": RandomForestClassifier(random_state=42),
    }
    metrics[feature_set_name] = {}
    for name, model in candidates.items():
        result, fitted_model, selection_score = evaluate(
            name, model, X_train, X_test, y_train, y_test
        )
        metrics[feature_set_name][name] = (result, selection_score, fitted_model)

before_log = metrics["before"]["logistic_regression"][0]
before_forest = metrics["before"]["random_forest"][0]
after_log = metrics["after"]["logistic_regression"][0]
after_forest = metrics["after"]["random_forest"][0]

best_name, (best_metrics, best_score, best_model) = max(
    (
        ("logistic_regression", metrics["after"]["logistic_regression"]),
        ("random_forest", metrics["after"]["random_forest"]),
    ),
    key=lambda item: item[1][1],
)
joblib.dump(best_model, "ml/model.joblib")


def row(label, values):
    return (
        f"| {label} | {values['precision']:.3f} | {values['recall']:.3f} "
        f"| {values['false_alarm']:.3f} |"
    )


with open("ml/metrics.md", "w") as output:
    output.write("# Build Failure Model Comparison\n\n")
    output.write("| Model / Features | Precision | Recall | False alarm rate |\n")
    output.write("|---|---:|---:|---:|\n")
    output.write(row("Logistic regression / 3 features", before_log) + "\n")
    output.write(row("Random forest / 3 features", before_forest) + "\n")
    output.write(row("Logistic regression / 5 features", after_log) + "\n")
    output.write(row("Random forest / 5 features", after_forest) + "\n")
    output.write(
        f"\nThe saved model is **{best_name.replace('_', ' ').title()}** "
        "because it has the strongest precision + recall - false alarm score "
        "after adding the two features.\n"
    )

if hasattr(best_model, "feature_importances_"):
    ranked = sorted(
        zip(FEATURES, best_model.feature_importances_), key=lambda item: item[1], reverse=True
    )
    print("Top 3 random forest feature importances:")
    for name, importance in ranked[:3]:
        print(f"{name}: {importance:.3f}")

print(f"Saved ml/model.joblib ({best_name})")
