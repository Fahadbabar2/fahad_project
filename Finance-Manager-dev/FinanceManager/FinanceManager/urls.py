from django.contrib import admin
from django.urls import path, include
from fin_manager.views import register

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('fin_manager.urls')),
    path('accounts/', include('django.contrib.auth.urls')),
    path('accounts/register/', register, name='register'),
]
