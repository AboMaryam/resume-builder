from django.urls import path
from . import views

app_name = 'resumes'

urlpatterns = [
    path('', views.home, name='home'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('create/', views.create_resume, name='create'),
    path('edit/<int:resume_id>/', views.edit_resume, name='edit'),
    path('preview/<int:resume_id>/', views.preview_resume, name='preview'),
    path('export/<int:resume_id>/', views.export_pdf, name='export'),
    path('delete/<int:resume_id>/', views.delete_resume, name='delete'),
    path('public/<int:resume_id>/', views.public_resume, name='public'),
]