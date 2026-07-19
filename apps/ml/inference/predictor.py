import joblib


class Predictor:

    def __init__(self):

        self.model = joblib.load(
            "saved_models/xgboost_buy.pkl"
        )

    def predict(self, features):

        probability = self.model.predict_proba(
            [features]
        )[0][1]

        return probability