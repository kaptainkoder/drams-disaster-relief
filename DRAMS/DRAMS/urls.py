from django.contrib import admin
from django.views.generic import TemplateView
from django.urls import include, path
from django.contrib.auth import views as auth_views
from django.conf import settings
from django.conf.urls.static import static
from uno import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', TemplateView.as_view(template_name='index.html'), name='index'),
    path('detect', TemplateView.as_view(template_name='detect.html'), name='detect'),
    path('alert', TemplateView.as_view(template_name='alert.html'), name='alert'),
]
