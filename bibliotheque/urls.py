from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('accounts.urls')),
    path('books/', include('books.urls')),
    path('reservations/', include('reservations.urls')),
    path('loans/', include('loans.urls')),
    path('', include('core.urls')),         # home + contact
    path('books/', include('books.urls')), # books
    path("dashboard/", include("dashboard.urls")),
]
if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )