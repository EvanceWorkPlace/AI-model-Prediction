from django.urls import path

from .views import (

    OpportunityScannerView

)


urlpatterns = [

    path(

        "opportunities/",

        OpportunityScannerView.as_view(),

        name="opportunities"

    )

]