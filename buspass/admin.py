from django.contrib import admin
from .models import Route, BusPass, StudentVerification, AdminUser

admin.site.register(Route)
admin.site.register(BusPass)
admin.site.register(StudentVerification)
admin.site.register(AdminUser)   # 🔥 ADD THIS