from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    """
    نموذج مستخدم مخصص يمكننا إضافة حقول إضافية له لاحقاً
    مثل: رقم الهاتف، تاريخ الميلاد، الصورة الشخصية، إلخ
    """
    phone = models.CharField(max_length=20, blank=True, null=True)
    birth_date = models.DateField(blank=True, null=True)
    
    def __str__(self):
        return self.email or self.username