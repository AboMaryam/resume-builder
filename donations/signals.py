# donations/signals.py
from paypal.standard.models import ST_PP_COMPLETED
from paypal.standard.ipn.signals import valid_ipn_received
from .models import Donation

def handle_paypal_payment(sender, **kwargs):
    """
    وظيفة معالجة الدفع عندما تستقبل PayPal إشعار الدفع (IPN).
    سيتم استدعاؤها تلقائياً عند وصول إشعار جديد.
    """
    ipn_obj = sender

    # التحقق من أن حالة الدفع هي "مكتمل"
    if ipn_obj.payment_status == ST_PP_COMPLETED:
        # إنشاء سجل تبرع في قاعدة البيانات
        Donation.objects.create(
            donor_name=ipn_obj.custom or 'Anonymous',
            donor_email=ipn_obj.payer_email,
            amount=ipn_obj.mc_gross,
            currency=ipn_obj.mc_currency,
            payment_method='paypal',
            transaction_id=ipn_obj.txn_id,
            status='completed',
        )
        # يمكنك إضافة أي إجراءات أخرى هنا، مثل إرسال بريد شكر للمستخدم

# ربط الوظيفة (listener) بالإشارة (signal)
valid_ipn_received.connect(handle_paypal_payment)