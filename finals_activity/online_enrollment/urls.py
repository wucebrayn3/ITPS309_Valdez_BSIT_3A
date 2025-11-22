from django.urls import path
from . import views

urlpatterns = [
    path('enroll/', views.enroll, name='enroll'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('', views.home, name='home'),
    path('student/<int:user_id>/', views.student_profile, name='student_profile'),
    path('profile/edit/', views.edit_profile, name='edit_profile'),
]
