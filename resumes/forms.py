from django import forms
from django.forms import inlineformset_factory
from .models import Resume, Experience, Education, Skill, Language, Certificate

class ResumeForm(forms.ModelForm):
    """نموذج السيرة الذاتية الرئيسي"""
    
    class Meta:
        model = Resume
        fields = [
            'title', 'template', 'full_name', 'job_title', 'email', 'phone',
            'address', 'birth_date', 'profile_image', 'summary', 'linkedin',
            'github', 'personal_website'
        ]
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'summary': forms.Textarea(attrs={'rows': 5, 'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: سيرتي الذاتية للمهندس'}),
            'full_name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'الاسم الثلاثي'}),
            'job_title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: مطور ويب'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'linkedin': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://linkedin.com/in/username'}),
            'github': forms.URLInput(attrs={'class': 'form-control', 'placeholder': 'https://github.com/username'}),
            'personal_website': forms.URLInput(attrs={'class': 'form-control'}),
        }

class ExperienceForm(forms.ModelForm):
    """نموذج الخبرات العملية"""
    
    class Meta:
        model = Experience
        fields = ['company', 'position', 'location', 'start_date', 'end_date', 'is_current', 'description']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 3, 'class': 'form-control'}),
            'company': forms.TextInput(attrs={'class': 'form-control'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'location': forms.TextInput(attrs={'class': 'form-control'}),
            'is_current': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }
    
    def clean(self):
        cleaned_data = super().clean()
        is_current = cleaned_data.get('is_current')
        end_date = cleaned_data.get('end_date')
        
        if is_current and end_date:
            self.add_error('end_date', 'إذا كانت هذه وظيفتك الحالية، اترك تاريخ الانتهاء فارغاً')
        return cleaned_data

class EducationForm(forms.ModelForm):
    """نموذج التعليم"""
    
    class Meta:
        model = Education
        fields = ['institution', 'degree', 'field_of_study', 'start_date', 'end_date', 'is_current', 'grade', 'description']
        widgets = {
            'start_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'end_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'rows': 2, 'class': 'form-control'}),
            'institution': forms.TextInput(attrs={'class': 'form-control'}),
            'field_of_study': forms.TextInput(attrs={'class': 'form-control'}),
            'grade': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: 3.5/4 أو جيد جداً'}),
            'is_current': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
        }

class SkillForm(forms.ModelForm):
    """نموذج المهارات"""
    
    class Meta:
        model = Skill
        fields = ['name', 'level', 'category']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: Python, Project Management'}),
            'level': forms.Select(attrs={'class': 'form-select'}),
            'category': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: تقنية, لغات, قيادة'}),
        }

class LanguageForm(forms.ModelForm):
    """نموذج اللغات"""
    
    class Meta:
        model = Language
        fields = ['name', 'level']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'مثال: العربية, الإنجليزية'}),
            'level': forms.Select(attrs={'class': 'form-select'}),
        }

class CertificateForm(forms.ModelForm):
    """نموذج الشهادات"""
    
    class Meta:
        model = Certificate
        fields = ['name', 'issuer', 'date_issued', 'expiry_date', 'credential_id', 'credential_url']
        widgets = {
            'date_issued': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'expiry_date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'issuer': forms.TextInput(attrs={'class': 'form-control'}),
            'credential_id': forms.TextInput(attrs={'class': 'form-control'}),
            'credential_url': forms.URLInput(attrs={'class': 'form-control'}),
        }

# إنشاء Formsets لإدارة مجموعات من النماذج (لإضافة خبرات متعددة في نفس الصفحة)
ExperienceFormSet = inlineformset_factory(
    Resume, Experience, form=ExperienceForm,
    fields=['company', 'position', 'location', 'start_date', 'end_date', 'is_current', 'description'],
    extra=1, can_delete=True
)

EducationFormSet = inlineformset_factory(
    Resume, Education, form=EducationForm,
    fields=['institution', 'degree', 'field_of_study', 'start_date', 'end_date', 'is_current', 'grade', 'description'],
    extra=1, can_delete=True
)

SkillFormSet = inlineformset_factory(
    Resume, Skill, form=SkillForm,
    fields=['name', 'level', 'category'],
    extra=1, can_delete=True
)

LanguageFormSet = inlineformset_factory(
    Resume, Language, form=LanguageForm,
    fields=['name', 'level'],
    extra=1, can_delete=True
)

CertificateFormSet = inlineformset_factory(
    Resume, Certificate, form=CertificateForm,
    fields=['name', 'issuer', 'date_issued', 'expiry_date', 'credential_id', 'credential_url'],
    extra=1, can_delete=True
)