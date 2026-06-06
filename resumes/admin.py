from django.contrib import admin
from .models import Resume, Experience, Education, Skill, Language, Certificate

class ExperienceInline(admin.TabularInline):
    model = Experience
    extra = 1

class EducationInline(admin.TabularInline):
    model = Education
    extra = 1

class SkillInline(admin.TabularInline):
    model = Skill
    extra = 1

class LanguageInline(admin.TabularInline):
    model = Language
    extra = 1

class CertificateInline(admin.TabularInline):
    model = Certificate
    extra = 1

@admin.register(Resume)
class ResumeAdmin(admin.ModelAdmin):
    list_display = ['full_name', 'job_title', 'email', 'user', 'created_at']
    list_filter = ['template', 'created_at']
    search_fields = ['full_name', 'email', 'job_title']
    inlines = [ExperienceInline, EducationInline, SkillInline, LanguageInline, CertificateInline]

@admin.register(Experience)
class ExperienceAdmin(admin.ModelAdmin):
    list_display = ['position', 'company', 'resume', 'start_date', 'end_date']
    list_filter = ['is_current', 'start_date']
    search_fields = ['position', 'company']

@admin.register(Education)
class EducationAdmin(admin.ModelAdmin):
    list_display = ['degree', 'field_of_study', 'institution', 'start_date', 'end_date']
    list_filter = ['degree', 'is_current']
    search_fields = ['institution', 'field_of_study']

@admin.register(Skill)
class SkillAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'category', 'resume']
    list_filter = ['level', 'category']
    search_fields = ['name']

@admin.register(Language)
class LanguageAdmin(admin.ModelAdmin):
    list_display = ['name', 'level', 'resume']
    list_filter = ['level']
    search_fields = ['name']

@admin.register(Certificate)
class CertificateAdmin(admin.ModelAdmin):
    list_display = ['name', 'issuer', 'date_issued', 'resume']
    list_filter = ['date_issued']
    search_fields = ['name', 'issuer']