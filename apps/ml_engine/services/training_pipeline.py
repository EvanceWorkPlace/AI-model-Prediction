from apps.ml_engine.services.time_splitter import (
    TimeSeriesSplitter
)

from apps.ml_engine.services.preprocessor import (
    MLPreprocessor
)

from apps.ml_engine.training.train_xgboost import (
    XGBoostTrainer
)


class TrainingPipeline:

    def run(

        self,

        dataframe

    ):

        # ==========================================
        # 1. TIME SPLIT
        # ==========================================

        splitter = (

            TimeSeriesSplitter()

        )

        splits = splitter.split(

            dataframe

        )

        train = splits["train"]

        validation = splits["validation"]

        test = splits["test"]

        # ==========================================
        # 2. PREPROCESS
        # ==========================================

        preprocessor = (

            MLPreprocessor()

        )

        X_train, y_train = (

            preprocessor

            .fit_transform(

                train

            )

        )

        X_validation = (

            preprocessor

            .transform(

                validation

            )

        )

        y_validation = (

            validation["label"]

        )

        X_test = (

            preprocessor

            .transform(

                test

            )

        )

        y_test = (

            test["label"]

        )

        # ==========================================
        # 3. TRAIN
        # ==========================================

        trainer = (

            XGBoostTrainer()

        )

        trainer.train(

            X_train,

            y_train,

            X_validation,

            y_validation

        )

        # ==========================================
        # 4. EVALUATE
        # ==========================================

        metrics = (

            trainer.evaluate(

                X_test,

                y_test

            )

        )

        # ==========================================
        # 5. SAVE
        # ==========================================

        trainer.save(

            metrics

        )

        return {

            "metrics":

                metrics,

            "train_samples":

                len(train),

            "validation_samples":

                len(validation),

            "test_samples":

                len(test)

        }