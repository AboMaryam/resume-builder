from django.db import models
from django.conf import settings

class Donation(models.Model):
    """نموذج التبرعات"""
    
    STATUS_CHOICES = [
        ('pending', 'قيد الانتظار'),
        ('completed', 'مكتمل'),
        ('failed', 'فشل'),
        ('refunded', 'تم الاسترداد'),
    ]
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)
    donor_name = models.CharField(max_length=100, verbose_name="اسم المتبرع")
    donor_email = models.EmailField(verbose_name="البريد الإلكتروني")
    amount = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="المبلغ")
    currency = models.CharField(max_length=3, default='USD', verbose_name="العملة")
    message = models.TextField(blank=True, null=True, verbose_name="رسالة للمطور")
    
    payment_method = models.CharField(max_length=50, choices=[('paypal', 'PayPal'), ('stripe', 'Stripe')])
    transaction_id = models.CharField(max_length=255, blank=True, null=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
        verbose_name = "تبرع"
        verbose_name_plural = "التبرعات"
    
    def __str__(self):
        return f"{self.donor_name} - {self.amount} {self.currency}"