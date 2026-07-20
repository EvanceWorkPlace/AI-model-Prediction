from abc import ABC, abstractmethod


class BaseMarketDataProvider(

    ABC

):

    @abstractmethod
    def get_candles(

        self,

        pair,

        timeframe,

        limit=500

    ):

        raise NotImplementedError

    @abstractmethod
    def get_latest_price(

        self,

        pair

    ):

        raise NotImplementedError

    @abstractmethod
    def get_historical_candles(

        self,

        pair,

        timeframe,

        start_date=None,

        end_date=None

    ):

        raise NotImplementedError