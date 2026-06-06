from django.urls import path
from . import views

app_name = 'donations'

urlpatterns = [
    path('', views.donate_page, name='donate_page'),
    path('create-stripe-session/', views.create_stripe_checkout, name='create_stripe_session'),
    path('paypal/', views.paypal_payment, name='paypal_payment'),
    path('thank-you/', views.thank_you, name='thank_you'),
]