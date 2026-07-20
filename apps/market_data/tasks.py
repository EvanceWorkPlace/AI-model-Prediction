from celery import shared_task

from market_data.services.ingestion import (

    CandleIngestionService

)

from market_data.services.validation import (

    CandleValidationService

)

from market_data.services.pipeline import (

    MarketAnalysisPipeline

)

from apps.ai_agent.opportunity.pair_universe import (

    get_forex_pairs

)


@shared_task
def update_pair(

    pair,

    timeframe

):

    ingestion = (

        CandleIngestionService()

    )

    result = ingestion.ingest(

        pair,

        timeframe,

        limit=500

    )

    return {

        "pair":
            pair,

        "timeframe":
            timeframe,

        "result":
            result

    }


@shared_task
def update_all_pairs(

    timeframe

):

    pairs = get_forex_pairs()

    results = []

    for pair in pairs:

        result = update_pair.delay(

            pair,

            timeframe

        )

        results.append(

            {

                "pair":
                    pair,

                "task_id":
                    result.id

            }

        )

    return results

@shared_task
def analyze_pair(

    pair

):

    pipeline = (

        MarketAnalysisPipeline()

    )

    return pipeline.process(

        pair

    )

@shared_task
def update_pair(

    pair,

    timeframe

):

    ingestion = (

        CandleIngestionService()

    )

    result = ingestion.ingest(

        pair,

        timeframe,

        limit=500

    )

    # ==========================================
    # TRIGGER AI ANALYSIS
    # ==========================================

    if result.get(

        "saved",

        0

    ) > 0:

        analyze_pair.delay(

            pair

        )

    return {

        "pair":
            pair,

        "timeframe":
            timeframe,

        "result":
            result

    }