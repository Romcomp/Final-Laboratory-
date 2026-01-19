from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('profile/', views.profile_view, name='profile'),
    path('services/', views.service_forms, name='services'),
    path('services/delete/<int:pk>/', views.delete_service_form, name='delete_service_form'),
    path('feedback/', views.submit_feedback, name='feedback'),
    path('feedback/delete/<int:pk>/', views.delete_feedback, name='delete_feedback'),
    path('departments/', views.department_list, name='departments'),
    path('departments/<int:pk>/', views.department_detail, name='department_detail'),
    path('staff/add-event/', views.add_event, name='add_event'),
    path('staff/add-announcement/', views.add_announcement, name='add_announcement'),
    path('accounts/login/', auth_views.LoginView.as_view(template_name='core/login.html'), name='login'),
    path('accounts/logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('staff/add-student/', views.admin_add_student, name='admin_add_student'),
]
