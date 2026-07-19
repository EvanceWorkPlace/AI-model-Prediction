from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score,
    log_loss,
    confusion_matrix
)


class ClassificationMetrics:

    def calculate(
        self,
        y_true,
        y_pred,
        probabilities
    ):

        tn, fp, fn, tp = confusion_matrix(
            y_true,
            y_pred
        ).ravel()

        return {

            "accuracy": float(
                accuracy_score(
                    y_true,
                    y_pred
                )
            ),

            "precision": float(
                precision_score(
                    y_true,
                    y_pred,
                    zero_division=0
                )
            ),

            "recall": float(
                recall_score(
                    y_true,
                    y_pred,
                    zero_division=0
                )
            ),

            "f1": float(
                f1_score(
                    y_true,
                    y_pred,
                    zero_division=0
                )
            ),

            "roc_auc": float(
                roc_auc_score(
                    y_true,
                    probabilities
                )
            ),

            "log_loss": float(
                log_loss(
                    y_true,
                    probabilities
                )
            ),

            "true_positive": int(tp),

            "true_negative": int(tn),

            "false_positive": int(fp),

            "false_negative": int(fn)

        }