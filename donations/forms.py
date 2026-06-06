from django import forms

class DonationForm(forms.Form):
    """نموذج التبرع"""
    
    amount_choices = [
        (5, '5 دولار'),
        (10, '10 دولار'),
        (20, '20 دولار'),
        (50, '50 دولار'),
        (100, '100 دولار'),
        ('custom', 'مبلغ مخصص'),
    ]
    
    amount_select = forms.ChoiceField(
        choices=amount_choices, 
        widget=forms.RadioSelect,
        label="اختر المبلغ"
    )
    amount_custom = forms.DecimalField(
        required=False, 
        min_value=1, 
        max_value=10000,
        label="مبلغ مخصص (بالدولار)",
        widget=forms.NumberInput(attrs={'class': 'form-control', 'placeholder': 'مثلاً: 25'})
    )
    donor_name = forms.CharField(max_length=100, required=True, label="الاسم")
    donor_email = forms.EmailField(required=True, label="البريد الإلكتروني")
    message = forms.CharField(widget=forms.Textarea, required=False, label="رسالة (اختياري)")
    payment_method = forms.ChoiceField(
        choices=[('paypal', 'PayPal'), ('stripe', 'بطاقة ائتمان - Stripe')],
        widget=forms.RadioSelect,
        label="طريقة الدفع"
    )
    
    def clean(self):
        cleaned_data = super().clean()
        amount_select = cleaned_data.get('amount_select')
        amount_custom = cleaned_data.get('amount_custom')
        
        if amount_select == 'custom' and not amount_custom:
            raise forms.ValidationError("الرجاء إدخال مبلغ التبرع")
        
        if amount_custom:
            cleaned_data['amount'] = amount_custom
        else:
            cleaned_data['amount'] = int(amount_select)
        
        return cleaned_data