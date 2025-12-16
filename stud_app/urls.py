from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.home, name='home'),
    path('about/', views.about, name='about'),
    path('register/', views.register_student, name='register_student'),

    # Correct login flow (asks username & password normally)
    path('accounts/login/', auth_views.LoginView.as_view(
        template_name='login.html',
        next_page='register_student'
    ), name='login'),

    # Logout route
    path('accounts/logout/', auth_views.LogoutView.as_view(
        next_page='login'
    ), name='logout'),
]
