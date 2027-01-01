"""
URL configuration for HealthAdviceGroup project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from app1 import views
from app1.views import register
from app1.views import login_request
from django.contrib.auth import views as auth_views
from app1.views import MyPasswordChangeView
from app1.views import risk_assessment
from app1.views import update_profile
from app1.views import RiskAssessmentAdminListView, RiskAssessmentAdminCreateView, RiskAssessmentAdminUpdateView, RiskAssessmentAdminDeleteView



urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),
    path('login/', login_request, name='login'),
    path('password_reset/', auth_views.PasswordResetView.as_view(template_name='registration/password_reset_form.html'), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(template_name='registration/password_reset_done.html'), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(template_name='registration/password_reset_confirm.html'), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(template_name='registration/password_reset_complete.html'), name='password_reset_complete'),
    path('profile/', views.profile, name='profile'),
    path('logout/', views.logout_view, name='logout'),
    path('password_change/', MyPasswordChangeView.as_view(), name='password_change'), #this
    path('password_change/done/', auth_views.PasswordChangeDoneView.as_view(template_name='password_change_done.html'), name='password_change_done'), #this
    path('terms_and_conditions/', views.terms_and_conditions, name='terms_and_conditions'),
    path('advice/', views.advice, name='advice'),
    path('advice/asthma_article', views.asthma_article, name='asthma_article'),
    path('advice/extremeweather_article', views.extremeweather_article, name='extremeweather_article'),
    path('advice/environmentalconditions_article', views.environmentalconditions_article, name='environmentalconditions_article'),
    path('advice/airquality_article', views.airquality_article, name='airquality_article'),
    path('advice/healthyliving_article', views.healthyliving_article, name='healthyliving_article'),
    path('advice/hospitals_article', views.hospitals_article, name='hospitals_article'),
    path('advice/bookingappointments_article', views.bookingappointments_article, name='bookingappointments_article'),
    path('advice/fitness_article', views.fitness_article, name='fitness_article'),
    path('advice/healthyeating_article', views.healthyeating_article, name='healthyeating_article'),
    path('weathertracker/', views.weather_tracker, name='weather_tracker'),
    path('airqualitytracker/', views.airquality_tracker, name='airquality_tracker'),
    path('privacypolicy/', views.privacypolicy, name='privacypolicy'),
    path('risk_assessment/', views.risk_assessment, name='risk_assessment'),
    path('adminsuccess/', views.adminsuccess, name='adminsuccess'),
    path('risk_assessment_success/', views.riskassessmentsuccess, name='riskassessmentsuccess'),
    path('contact/', views.contact, name='contact'),
    path('profile/update/', views.update_profile, name='update_profile'), #this
    path('my_bookings/', views.my_bookings, name='my_bookings'),
    path('cancel_booking/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('clear_resolved/', views.clear_resolved, name='clear_resolved'),
    path('about_us/', views.about_us, name='about_us'),
    path('health_tracker/', views.health_tracker, name='health_tracker'),
    path('my_health/', views.my_health, name='my_health'),
    path('risk_assessment/admin/', RiskAssessmentAdminListView.as_view(), name='risk_assessment_admin_list'),
    path('risk_assessment/admin/new/', RiskAssessmentAdminCreateView.as_view(), name='risk_assessment_admin_new'),
    path('risk_assessment/admin/<int:pk>/edit/', RiskAssessmentAdminUpdateView.as_view(), name='risk_assessment_admin_edit'),
    path('risk_assessment/admin/<int:pk>/delete/', RiskAssessmentAdminDeleteView.as_view(), name='risk_assessment_admin_delete'),
    path('health_tracker_success/', views.health_tracker_success, name='health_tracker_success'),
    path('admin_view', views.admin_view, name='admin_view'),
    path('edit_admin_view/<int:pk>/', views.edit_admin_view, name='edit_admin_view'),
    path('delete_admin_view/<int:pk>/', views.delete_admin_view, name='delete_admin_view'),
    






]
