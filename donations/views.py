from django.shortcuts import render, redirect
from django.contrib import messages
from django.http import JsonResponse
from django.conf import settings
from django.urls import reverse
from django.db import models  # ✅ أضف هذا السطر
from .forms import DonationForm
from .models import Donation
import stripe
import json

stripe.api_key = settings.STRIPE_SECRET_KEY

def donate_page(request):
    """صفحة التبرع الرئيسية"""
    if request.method == 'POST':
        form = DonationForm(request.POST)
        if form.is_valid():
            # حفظ بيانات التبرع مؤقتاً في الجلسة
            request.session['donation_data'] = {
                'amount': str(form.cleaned_data['amount']),
                'donor_name': form.cleaned_data['donor_name'],
                'donor_email': form.cleaned_data['donor_email'],
                'message': form.cleaned_data.get('message', ''),
                'payment_method': form.cleaned_data['payment_method'],
            }
            
            if form.cleaned_data['payment_method'] == 'paypal':
                # توجيه إلى PayPal
                return redirect('donations:paypal_payment')
            else:
                # Stripe - نعيد استجابة JSON للتكامل مع Stripe Checkout
                return JsonResponse({
                    'success': True,
                    'payment_method': 'stripe'
                })
    else:
        form = DonationForm()
    
    # إحصائيات التبرعات
    total_donations = Donation.objects.filter(status='completed').aggregate(
        total=models.Sum('amount')  # ✅ الآن models معرف بشكل صحيح
    )['total'] or 0
    
    recent_donations = Donation.objects.filter(
        status='completed'
    ).exclude(donor_name__icontains='anonymous')[:10]
    
    # حساب النسبة المئوية (مثال: هدف 1000 دولار)
    goal_amount = 1000  # يمكنك تغيير هذا الهدف
    total_donations_percent = min(int((total_donations / goal_amount) * 100), 100) if goal_amount > 0 else 0
    
    context = {
        'form': form,
        'stripe_public_key': settings.STRIPE_PUBLIC_KEY,
        'total_donations': total_donations,
        'total_donations_percent': total_donations_percent,
        'recent_donations': recent_donations,
    }
    return render(request, 'donations/donate.html', context)


def create_stripe_checkout(request):
    """إنشاء جلسة دفع Stripe (للتبرع بمبلغ مخصص)"""
    if request.method == 'POST':
        data = json.loads(request.body)
        amount = int(float(data['amount']) * 100)  # تحويل إلى سنتات
        
        try:
            checkout_session = stripe.checkout.Session.create(
                payment_method_types=['card'],
                line_items=[{
                    'price_data': {
                        'currency': 'usd',
                        'unit_amount': amount,
                        'product_data': {
                            'name': 'تبرع لدعم منشئ السير الذاتية',
                            'description': 'شكراً لدعمك! تبرعك يساعد في تطوير الموقع وإضافة ميزات جديدة.',
                        },
                    },
                    'quantity': 1,
                }],
                mode='payment',
                submit_type='donate',
                success_url=request.build_absolute_uri(reverse('donations:thank_you')),
                cancel_url=request.build_absolute_uri(reverse('donations:donate_page')),
                customer_email=data.get('email'),
                metadata={
                    'donor_name': data.get('name', ''),
                    'message': data.get('message', ''),
                }
            )
            return JsonResponse({'sessionId': checkout_session['id']})
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=400)
    
    return JsonResponse({'error': 'Invalid request'}, status=400)


def paypal_payment(request):
    """إعداد دفع PayPal"""
    donation_data = request.session.get('donation_data')
    if not donation_data:
        return redirect('donations:donate_page')
    
    from paypal.standard.forms import PayPalPaymentsForm
    
    # بناء عنوان notify_url كامل
    notify_url = request.build_absolute_uri(reverse('paypal-ipn'))
    
    paypal_dict = {
        'business': settings.PAYPAL_RECEIVER_EMAIL,
        'amount': donation_data['amount'],
        'item_name': 'تبرع لدعم منشئ السير الذاتية',
        'item_number': str(int(float(donation_data['amount']) * 100)),
        'currency_code': 'USD',
        'notify_url': notify_url,  # استخدام المسار الصحيح
        'return_url': request.build_absolute_uri(reverse('donations:thank_you')),
        'cancel_return': request.build_absolute_uri(reverse('donations:donate_page')),
        'custom': donation_data.get('donor_name', ''),
    }
    
    form = PayPalPaymentsForm(initial=paypal_dict)
    context = {
        'form': form,
        'donation_data': donation_data,
    }
    return render(request, 'donations/paypal_payment.html', context)

def thank_you(request):
    """صفحة الشكر بعد التبرع"""
    # حذف بيانات التبرع من الجلسة
    if 'donation_data' in request.session:
        del request.session['donation_data']
    
    return render(request, 'donations/thank_you.html')