from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render
from django.urls import path

def register(request):
    form = UserCreationForm(data=request.POST or None)
    if request.method == 'POST' and form.is_valid():
        user = form.save()
        login(request, user)
        return redirect('MainApp:index')
    return render(request, 'registration/register.html', {'form': form})

urlpatterns = [path('register/', register, name='register')]
