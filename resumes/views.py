from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.template.loader import render_to_string
from django.urls import reverse
from weasyprint import HTML
from .models import Resume
from django.utils.timezone import now
from .models import ResumeView
from .forms import (
    ResumeForm, ExperienceFormSet, EducationFormSet, 
    SkillFormSet, LanguageFormSet, CertificateFormSet
)




def get_client_ip(request):
    """الحصول على IP الزائر"""
    x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
    if x_forwarded_for:
        ip = x_forwarded_for.split(',')[0]
    else:
        ip = request.META.get('REMOTE_ADDR')
    return ip

@login_required
def public_resume(request, resume_id, slug=None):
    """عرض السيرة بشكل عام (للمشاركة)"""
    resume = get_object_or_404(Resume, id=resume_id)
    
    # تسجيل المشاهدة
    ResumeView.objects.create(
        resume=resume,
        viewer_ip=get_client_ip(request),
        viewer_user_agent=request.META.get('HTTP_USER_AGENT', '')[:500]
    )
    
    return render(request, 'resumes/public_resume.html', {'resume': resume})

def home(request):
    """الصفحة الرئيسية"""
    return render(request, 'resumes/home.html')

@login_required
def dashboard(request):
    """لوحة تحكم المستخدم لعرض سيراته الذاتية"""
    resumes = Resume.objects.filter(user=request.user)
    return render(request, 'resumes/dashboard.html', {'resumes': resumes})

@login_required
def create_resume(request):
    """إنشاء سيرة ذاتية جديدة مع جميع الأقسام"""
    
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES)
        
        experience_formset = ExperienceFormSet(request.POST, prefix='experiences')
        education_formset = EducationFormSet(request.POST, prefix='educations')
        skill_formset = SkillFormSet(request.POST, prefix='skills')
        language_formset = LanguageFormSet(request.POST, prefix='languages')
        certificate_formset = CertificateFormSet(request.POST, prefix='certificates')
        
        if form.is_valid() and all([
            experience_formset.is_valid(), 
            education_formset.is_valid(), 
            skill_formset.is_valid(),
            language_formset.is_valid(),
            certificate_formset.is_valid()
        ]):
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            
            experience_formset.instance = resume
            experience_formset.save()
            
            education_formset.instance = resume
            education_formset.save()
            
            skill_formset.instance = resume
            skill_formset.save()
            
            language_formset.instance = resume
            language_formset.save()
            
            certificate_formset.instance = resume
            certificate_formset.save()
            
            messages.success(request, 'تم إنشاء السيرة الذاتية بنجاح!')
            return redirect('resumes:preview', resume_id=resume.id)
        else:
            messages.error(request, 'يرجى تصحيح الأخطاء في النموذج')
    else:
        form = ResumeForm()
        experience_formset = ExperienceFormSet(prefix='experiences')
        education_formset = EducationFormSet(prefix='educations')
        skill_formset = SkillFormSet(prefix='skills')
        language_formset = LanguageFormSet(prefix='languages')
        certificate_formset = CertificateFormSet(prefix='certificates')
    
    return render(request, 'resumes/create_resume.html', {
        'form': form,
        'experience_formset': experience_formset,
        'education_formset': education_formset,
        'skill_formset': skill_formset,
        'language_formset': language_formset,
        'certificate_formset': certificate_formset,
    })

@login_required
def edit_resume(request, resume_id):
    """تعديل سيرة ذاتية موجودة"""
    
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    
    if request.method == 'POST':
        form = ResumeForm(request.POST, request.FILES, instance=resume)
        
        experience_formset = ExperienceFormSet(request.POST, instance=resume, prefix='experiences')
        education_formset = EducationFormSet(request.POST, instance=resume, prefix='educations')
        skill_formset = SkillFormSet(request.POST, instance=resume, prefix='skills')
        language_formset = LanguageFormSet(request.POST, instance=resume, prefix='languages')
        certificate_formset = CertificateFormSet(request.POST, instance=resume, prefix='certificates')
        
        if form.is_valid() and all([
            experience_formset.is_valid(),
            education_formset.is_valid(),
            skill_formset.is_valid(),
            language_formset.is_valid(),
            certificate_formset.is_valid()
        ]):
            form.save()
            experience_formset.save()
            education_formset.save()
            skill_formset.save()
            language_formset.save()
            certificate_formset.save()
            
            messages.success(request, 'تم تحديث السيرة الذاتية بنجاح!')
            return redirect('resumes:preview', resume_id=resume.id)
        else:
            messages.error(request, 'يرجى تصحيح الأخطاء')
    else:
        form = ResumeForm(instance=resume)
        experience_formset = ExperienceFormSet(instance=resume, prefix='experiences')
        education_formset = EducationFormSet(instance=resume, prefix='educations')
        skill_formset = SkillFormSet(instance=resume, prefix='skills')
        language_formset = LanguageFormSet(instance=resume, prefix='languages')
        certificate_formset = CertificateFormSet(instance=resume, prefix='certificates')
    
    return render(request, 'resumes/create_resume.html', {
        'form': form,
        'experience_formset': experience_formset,
        'education_formset': education_formset,
        'skill_formset': skill_formset,
        'language_formset': language_formset,
        'certificate_formset': certificate_formset,
        'edit_mode': True,
        'resume': resume,
    })

@login_required
def preview_resume(request, resume_id):
    """معاينة السيرة الذاتية قبل التصدير"""
    
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    return render(request, 'resumes/preview_resume.html', {'resume': resume})

@login_required
def export_pdf(request, resume_id):
    """تصدير السيرة الذاتية إلى PDF"""
    
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    
    # معالجة الصورة الشخصية إذا وجدت
    profile_image_url = None
    if resume.profile_image:
        profile_image_url = request.build_absolute_uri(resume.profile_image.url)
    
    html_string = render_to_string('resumes/pdf_template.html', {
        'resume': resume,
        'profile_image_url': profile_image_url,
    })
    
    # إنشاء ملف PDF
    html = HTML(string=html_string, base_url=request.build_absolute_uri())
    pdf = html.write_pdf()
    
    # إرسال الملف للمستخدم
    response = HttpResponse(pdf, content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="resume_{resume.full_name}.pdf"'
    return response

@login_required
def delete_resume(request, resume_id):
    """حذف سيرة ذاتية"""
    
    resume = get_object_or_404(Resume, id=resume_id, user=request.user)
    if request.method == 'POST':
        resume.delete()
        messages.success(request, 'تم حذف السيرة الذاتية بنجاح')
        return redirect('resumes:dashboard')
    
    return render(request, 'resumes/confirm_delete.html', {'resume': resume})