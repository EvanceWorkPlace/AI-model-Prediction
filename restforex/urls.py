from django.contrib import admin
from django.urls import path , include
from django.conf import settings
from django.conf.urls.static import static


urlpatterns = [
    path('admin/', admin.site.urls),
    path('/', include('apps.market.urls')),
    path(

    "api/ai-agent/",

    include(

        "apps.ai_agent.api.urls"

    )
   

    ),
    path("api/market-data/",include("apps.market_data.api.urls"))

    
    #path('auth/', include('apps.authentication.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
