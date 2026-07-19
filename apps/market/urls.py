from django.urls import path

from .views import CurrencyPairView

urlpatterns = [

    path(
        'pairs/',
        CurrencyPairView.as_view()
    )
 
]