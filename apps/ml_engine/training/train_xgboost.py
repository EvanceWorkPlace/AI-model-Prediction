import os

import joblib

import pandas as pd

from xgboost import XGBClassifier

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    roc_auc_score
)

from apps.ml_engine.ml.model_config import (
    MODEL_PATH,
    FEATURES_PATH,
    METRICS_PATH
)


class XGBoostTrainer:

    def __init__(self):

        self.model = None

        self.feature_names = None

    def train(

        self,

        X_train,

        y_train,

        X_validation,

        y_validation

    ):

        self.feature_names = list(

            X_train.columns

        )

        # ==========================================
        # CALCULATE CLASS IMBALANCE
        # ==========================================

        positive = (

            y_train == 1

        ).sum()

        negative = (

            y_train == 0

        ).sum()

        scale_pos_weight = (

            negative / positive

            if positive > 0

            else 1

        )

        # ==========================================
        # CREATE MODEL
        # ==========================================

        self.model = XGBClassifier(

            n_estimators=500,

            max_depth=5,

            learning_rate=0.03,

            subsample=0.8,

            colsample_bytree=0.8,

            min_child_weight=5,

            gamma=0.1,

            reg_alpha=0.1,

            reg_lambda=1.0,

            objective="binary:logistic",

            eval_metric="logloss",

            scale_pos_weight=(
                scale_pos_weight
            ),

            random_state=42,

            n_jobs=-1

        )

        # ==========================================
        # TRAIN
        # ==========================================

        self.model.fit(

            X_train,

            y_train,

            eval_set=[

                (

                    X_validation,

                    y_validation

                )

            ],

            verbose=False

        )

        return self.model

    def evaluate(

        self,

        X_test,

        y_test

    ):

        predictions = (

            self.model

            .predict(

                X_test

            )

        )

        probabilities = (

            self.model

            .predict_proba(

                X_test

            )[:, 1]

        )

        metrics = {

            "accuracy":

                accuracy_score(

                    y_test,

                    predictions

                ),

            "precision":

                precision_score(

                    y_test,

                    predictions,

                    zero_division=0

                ),

            "recall":

                recall_score(

                    y_test,

                    predictions,

                    zero_division=0

                ),

            "f1":

                f1_score(

                    y_test,

                    predictions,

                    zero_division=0

                ),

            "roc_auc":

                roc_auc_score(

                    y_test,

                    probabilities

                )

        }

        return metrics

    def save(

        self,

        metrics

    ):

        os.makedirs(

            os.path.dirname(

                MODEL_PATH

            ),

            exist_ok=True

        )

        joblib.dump(

            self.model,

            MODEL_PATH

        )

        joblib.dump(

            self.feature_names,

            FEATURES_PATH

        )

        pd.Series(

            metrics

        ).to_json(

            METRICS_PATH

        )