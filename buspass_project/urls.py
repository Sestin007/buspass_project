from django.contrib import admin
from django.urls import path, include

# 🔥 ADD THESE
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('buspass.urls')),
]

# 🔥 ADD THIS LINE
urlpatterns += static(settings.STATIC_URL, document_root=settings.STATICFILES_DIRS[0])