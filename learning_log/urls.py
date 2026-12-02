from django.contrib import admin
from django.urls import include, path

urlpatterns = [path('admin/', admin.site.urls), path('users/', include(('django.contrib.auth.urls', 'users'), namespace='users')), path('users/', include('MainApp.urls_users')), path('', include('MainApp.urls'))]
