import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.metrics import (
    accuracy_score,
    balanced_accuracy_score,
    f1_score,
    classification_report,
    confusion_matrix
)

def evaluate_model(model, X_test, y_test, model_name="Model"):
    predictions = model.predict(X_test)

    print(f"\n{'=' * 50}")
    print(f"RESULTS: {model_name}")
    print(f"{'=' * 50}")

    print("\nAccuracy:",
          round(accuracy_score(y_test, predictions), 4))

    print("Balanced accuracy:",
          round(balanced_accuracy_score(y_test, predictions), 4))

    print("Macro F1:",
          round(f1_score(y_test, predictions, average="macro"), 4))

    print("\nClassification report:")
    print(classification_report(
        y_test,
        predictions,
        labels=[0, 1, 2, 3],
        target_names=[
            "Sharp decline",
            "Decline",
            "Growth",
            "Sharp growth"
        ],
        zero_division=0
    ))

    cm = confusion_matrix(y_test, predictions, labels=[0, 1, 2, 3])

    plt.figure(figsize=(7, 5))
    sns.heatmap(
        cm,
        annot=True,
        fmt="d",
        cmap="Blues",
        xticklabels=["Sharp decline", "Decline", "Growth", "Sharp growth"],
        yticklabels=["Sharp decline", "Decline", "Growth", "Sharp growth"]
    )

    plt.title(f"Confusion Matrix - {model_name}")
    plt.xlabel("Predicted")
    plt.ylabel("Actual")
    plt.tight_layout()
    plt.show()

    return predictions, cm