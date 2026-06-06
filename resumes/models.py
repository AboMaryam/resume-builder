from django.db import models
from django.conf import settings
from django.urls import reverse

class Resume(models.Model):
    """نموذج السيرة الذاتية الرئيسي"""
    
    # قوالب الألوان المتاحة
    class TemplateChoice(models.TextChoices):
        MODERN = 'modern', 'قالب حديث'
        PROFESSIONAL = 'professional', 'قالب احترافي'
        CREATIVE = 'creative', 'قالب إبداعي'
        MINIMAL = 'minimal', 'قالب بسيط'
    
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='resumes')
    title = models.CharField(max_length=100, verbose_name="عنوان السيرة")
    template = models.CharField(max_length=20, choices=TemplateChoice.choices, default=TemplateChoice.MODERN, verbose_name="القالب")
    
    # المعلومات الشخصية
    full_name = models.CharField(max_length=150, verbose_name="الاسم الكامل")
    job_title = models.CharField(max_length=100, verbose_name="المسمى الوظيفي")
    email = models.EmailField(verbose_name="البريد الإلكتروني")
    phone = models.CharField(max_length=20, verbose_name="رقم الهاتف")
    address = models.CharField(max_length=255, blank=True, verbose_name="العنوان")
    birth_date = models.DateField(null=True, blank=True, verbose_name="تاريخ الميلاد")
    profile_image = models.ImageField(upload_to='profile_pics/', blank=True, null=True, verbose_name="الصورة الشخصية")
    
    # الملخص المهني
    summary = models.TextField(verbose_name="الملخص المهني")
    
    # الروابط الاجتماعية (اختيارية)
    linkedin = models.URLField(blank=True, verbose_name="LinkedIn")
    github = models.URLField(blank=True, verbose_name="GitHub")
    personal_website = models.URLField(blank=True, verbose_name="الموقع الشخصي")
    
    # تواريخ الإنشاء والتعديل
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="تاريخ الإنشاء")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="تاريخ التعديل")
    
    class Meta:
        ordering = ['-updated_at']
        verbose_name = "سيرة ذاتية"
        verbose_name_plural = "السير الذاتية"
    
    def __str__(self):
        return f"{self.full_name} - {self.title}"
    
    def get_absolute_url(self):
        return reverse('resumes:detail', args=[str(self.id)])


class Experience(models.Model):
    """نموذج الخبرات العملية"""
    
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='experiences')
    company = models.CharField(max_length=200, verbose_name="اسم الشركة")
    position = models.CharField(max_length=100, verbose_name="المسمى الوظيفي")
    location = models.CharField(max_length=200, blank=True, verbose_name="الموقع")
    start_date = models.DateField(verbose_name="تاريخ البدء")
    end_date = models.DateField(null=True, blank=True, verbose_name="تاريخ الانتهاء")
    is_current = models.BooleanField(default=False, verbose_name="وظيفة حالية")
    description = models.TextField(verbose_name="وصف المهام والإنجازات")
    
    class Meta:
        ordering = ['-start_date']
        verbose_name = "خبرة عملية"
        verbose_name_plural = "الخبرات العملية"
    
    def __str__(self):
        return f"{self.position} في {self.company}"


class Education(models.Model):
    """نموذج التعليم والمؤهلات"""
    
    class DegreeChoice(models.TextChoices):
        BACHELOR = 'bachelor', 'بكالوريوس'
        MASTER = 'master', 'ماجستير'
        DOCTORATE = 'doctorate', 'دكتوراه'
        DIPLOMA = 'diploma', 'دبلوم'
        HIGH_SCHOOL = 'high_school', 'ثانوية عامة'
        OTHER = 'other', 'أخرى'
    
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='educations')
    institution = models.CharField(max_length=200, verbose_name="اسم المؤسسة التعليمية")
    degree = models.CharField(max_length=50, choices=DegreeChoice.choices, verbose_name="الدرجة العلمية")
    field_of_study = models.CharField(max_length=100, verbose_name="التخصص")
    start_date = models.DateField(verbose_name="تاريخ البدء")
    end_date = models.DateField(null=True, blank=True, verbose_name="تاريخ التخرج")
    is_current = models.BooleanField(default=False, verbose_name="دراسة حالية")
    grade = models.CharField(max_length=50, blank=True, verbose_name="التقدير/المعدل")
    description = models.TextField(blank=True, verbose_name="أنشطة إضافية")
    
    class Meta:
        ordering = ['-start_date']
        verbose_name = "تعليم"
        verbose_name_plural = "التعليم"
    
    def __str__(self):
        return f"{self.degree} في {self.field_of_study} - {self.institution}"


class Skill(models.Model):
    """نموذج المهارات"""
    
    class SkillLevel(models.TextChoices):
        BEGINNER = 'beginner', 'مبتدئ'
        INTERMEDIATE = 'intermediate', 'متوسط'
        ADVANCED = 'advanced', 'متقدم'
        EXPERT = 'expert', 'خبير'
    
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='skills')
    name = models.CharField(max_length=100, verbose_name="اسم المهارة")
    level = models.CharField(max_length=20, choices=SkillLevel.choices, default=SkillLevel.INTERMEDIATE, verbose_name="المستوى")
    category = models.CharField(max_length=50, blank=True, verbose_name="التصنيف (مثل: تقنية، لغات، إدارية)")
    
    class Meta:
        ordering = ['category', 'name']
        verbose_name = "مهارة"
        verbose_name_plural = "المهارات"
    
    def __str__(self):
        return self.name


class Language(models.Model):
    """نموذج اللغات"""
    
    class LanguageLevel(models.TextChoices):
        NATIVE = 'native', 'لغة أم'
        FLUENT = 'fluent', 'طلاقة'
        PROFESSIONAL = 'professional', 'إجادة تامة'
        CONVERSATIONAL = 'conversational', 'محادثة'
        BASIC = 'basic', 'أساسيات'
    
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='languages')
    name = models.CharField(max_length=100, verbose_name="اللغة")
    level = models.CharField(max_length=20, choices=LanguageLevel.choices, verbose_name="المستوى")
    
    class Meta:
        verbose_name = "لغة"
        verbose_name_plural = "اللغات"
    
    def __str__(self):
        return f"{self.name} - {self.get_level_display()}"


class Certificate(models.Model):
    """نموذج الشهادات المهنية"""
    
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='certificates')
    name = models.CharField(max_length=200, verbose_name="اسم الشهادة")
    issuer = models.CharField(max_length=200, verbose_name="الجهة المصدرة")
    date_issued = models.DateField(verbose_name="تاريخ الإصدار")
    expiry_date = models.DateField(null=True, blank=True, verbose_name="تاريخ الانتهاء")
    credential_id = models.CharField(max_length=100, blank=True, verbose_name="معرف الشهادة")
    credential_url = models.URLField(blank=True, verbose_name="رابط التحقق")
    
    class Meta:
        ordering = ['-date_issued']
        verbose_name = "شهادة"
        verbose_name_plural = "الشهادات"
    
    def __str__(self):
        return self.name
    
class ResumeView(models.Model):
    """نموذج لتتبع مشاهدات السيرة"""
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='views')
    viewer_ip = models.GenericIPAddressField()
    viewer_user_agent = models.TextField(blank=True)
    viewed_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-viewed_at']
    
    def __str__(self):
        return f"مشاهدة {self.resume.full_name} في {self.viewed_at}"


class Project(models.Model):
    """نموذج المشاريع"""
    resume = models.ForeignKey(Resume, on_delete=models.CASCADE, related_name='projects')
    name = models.CharField(max_length=200, verbose_name="اسم المشروع")
    description = models.TextField(verbose_name="وصف المشروع")
    technologies = models.CharField(max_length=500, verbose_name="التقنيات المستخدمة", blank=True)
    project_url = models.URLField(blank=True, verbose_name="رابط المشروع")
    github_url = models.URLField(blank=True, verbose_name="رابط GitHub")
    start_date = models.DateField(null=True, blank=True)
    end_date = models.DateField(null=True, blank=True)
    
    class Meta:
        ordering = ['-start_date']        