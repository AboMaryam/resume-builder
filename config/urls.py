from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from resumes import views as resumes_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('accounts/', include('allauth.urls')),
    path('', include('resumes.urls')),
    path('legal/', include('legal.urls')),
    path('donations/', include('donations.urls')),
    
    # ✅ أضف هذا السطر - مسارات PayPal IPN
    path('paypal/', include('paypal.standard.ipn.urls')),
    path('dashboard/', resumes_views.dashboard, name='dashboard'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)