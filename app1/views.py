import random
import traceback
from datetime import datetime

from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import PasswordChangeView
from django.core.mail import send_mail
from django.http import JsonResponse
from django.urls import reverse_lazy
from django.views.decorators.csrf import csrf_exempt
from django.contrib import messages
from django.conf import settings
from .forms import RegistrationForm, LoginForm, RiskAssessmentForm, ContactForm, UserUpdateForm, HealthTrackerForm
from .models import Contact
from .models import RiskAssessment
from django.utils import timezone
from django.db.models import Q 
from .models import HealthTracker
from django.views import generic
from django.contrib.auth.mixins import UserPassesTestMixin
from .models import RiskAssessment
from .forms import RiskAssessmentAdminForm


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            try:
                user = form.save()
                messages.success(request, 'Your account was created successfully.')
                return redirect('login')
            except Exception as e:
                messages.error(request, f'An error occurred: {e}')
        else:
            messages.error(request, 'There was an error with your form.')
    else:
        form = RegistrationForm()

    return render(request, 'register.html', {'register_form': form})

def login_request(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            username_or_email = form.cleaned_data.get("username_or_email")
            password = form.cleaned_data.get("password")
            
            # Try to authenticate with username
            user = authenticate(username=username_or_email, password=password)
            
            # If user is None, try to authenticate with email
            if user is None:
                try:
                    user = User.objects.get(email=username_or_email)
                    user = authenticate(username=user.username, password=password)
                except User.DoesNotExist:
                    pass
            
            if user is not None:
                login(request, user)
                return redirect("home")  # replace with your success url
            else:
                form.add_error(None, "Invalid username/email or password")
    else:
        form = LoginForm()
    return render(request, "login.html", {"form": form})


@login_required
def risk_assessment(request):
    if request.method == 'POST':
        form = RiskAssessmentForm(request.POST, user=request.user)
        if form.is_valid():
            risk_assessment = form.save(commit=False)
            risk_assessment.user = request.user

            # Check if the date and time are in the past
            now = timezone.now()
            if risk_assessment.date < now.date() or (risk_assessment.date == now.date() and risk_assessment.time <= now.time()):
                form.add_error(None, 'You cannot book that time as it has already passed.')
            else:
                risk_assessment.save()
                return redirect('riskassessmentsuccess')  # replace 'success_url' with the URL name of the success page

    else:
        form = RiskAssessmentForm(user=request.user)

    return render(request, 'risk_assessment.html', {'form': form})  # replace 'template_name.html' with the path to your template

def home(request):
    return render(request, 'home.html')


@login_required
def profile(request):
    return render(request, 'profile.html')

def logout_view(request):
    logout(request)
    return redirect('home')

class MyPasswordChangeView(PasswordChangeView):
    template_name = 'password_change_form.html'  # Replace with the name of your template
    success_url = reverse_lazy('password_change_done')  # Redirect to this URL when the password is changed successfully


def terms_and_conditions(request):
    return render(request, 'terms_and_conditions.html')

def advice(request):
    articles = [
        {'title': 'Asthma', 'img': 'images/asthma.png', 'desc': 'Advice for those who are dealing with asthma.', 'link': 'asthma_article'},
        {'title': 'Extreme Weather', 'img': 'images/extremeweather.png', 'desc': 'Advice for dealing with extreme weather conditions.', 'link': 'extremeweather_article'},
        {'title': 'Environmental Conditions', 'img': 'images/environmentalconditions.png', 'desc': 'Advice on adapting to various environmental conditions.', 'link': 'environmentalconditions_article'},
        {'title': 'Air Quality', 'img': 'images/airquality.png', 'desc': 'Advice on maintaining good air quality.', 'link': 'airquality_article'},
        {'title': 'Healthy Living', 'img': 'images/healthyliving.png', 'desc': 'Advice for maintaining a healthy lifestyle.', 'link': 'healthyliving_article'},
        {'title': 'Hospitals', 'img': 'images/hospitals.png', 'desc': 'Advice on navigating hospital visits.', 'link': 'hospitals_article'},
        {'title': 'Booking Appointments', 'img': 'images/bookingappointments.png', 'desc': 'Advice on booking medical appointments.', 'link': 'bookingappointments_article'},
        {'title': 'Fitness', 'img': 'images/fitness.png', 'desc': 'Advice on maintaining physical fitness.', 'link': 'fitness_article'},
        {'title': 'Healthy Eating', 'img': 'images/healthyeating.png', 'desc': 'Advice on maintaining a healthy diet.', 'link': 'healthyeating_article'},
    ]
    return render(request, 'advice.html', {'articles': articles})

def asthma_article(request):
    return render(request, 'articles/asthma.html')

def extremeweather_article(request):
    return render(request, 'articles/extremeweather.html')

def environmentalconditions_article(request):
    return render(request, 'articles/environmentalconditions.html')

def airquality_article(request):
    return render(request, 'articles/airquality.html')

def healthyliving_article(request):
    return render(request, 'articles/healthyliving.html')

def hospitals_article(request):
    return render(request, 'articles/hospitals.html')

def bookingappointments_article(request):
    return render(request, 'articles/bookingappointments.html')

def fitness_article(request):
    return render(request, 'articles/fitness.html')

def healthyeating_article(request):
    return render(request, 'articles/healthyeating.html')

def weather_tracker(request):
    return render(request, 'weathertracker.html')

def airquality_tracker(request):
    return render(request, 'airqualitytracker.html')

def privacypolicy(request):
    return render(request, 'privacypolicy.html')


from django.contrib import messages

from django.shortcuts import render, get_object_or_404


def adminsuccess(request):
    return render(request, 'adminsuccess.html')

def riskassessmentsuccess(request):
    return render(request, 'risk_assessment_success.html')


def contact(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return JsonResponse({'success': True})
        else:
            print(form.errors)  # Print form errors
            return JsonResponse({'error': form.errors}, status=400)
    else:
        return JsonResponse({'error': 'Invalid Method'}, status=400)


# views.py
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.shortcuts import render, redirect
from .forms import UserUpdateForm

@login_required
def update_profile(request):
    if request.method == 'POST':
        form = UserUpdateForm(request.POST, instance=request.user)
        current_password = request.POST.get('current_password')

        if form.is_valid():
            # Check the current password before updating the user object
            if request.user.check_password(current_password):
                if form.has_changed():  # Check if the form has changed
                    form.save()  # Save the form after updating the user's details
                    messages.success(request, f'Your account has been updated!')
                else:
                    messages.info(request, f'All details you have entered are the exact same. Please change something.')
                return redirect('profile')
            else:
                messages.error(request, f'Incorrect current password!')
    else:
        form = UserUpdateForm(instance=request.user)

    return render(request, 'userupdateform.html', {'form': form})

@login_required
def my_bookings(request):
    bookings = RiskAssessment.objects.filter(user=request.user)
    return render(request, 'my_bookings.html', {'bookings': bookings, 'now': timezone.now().date()})

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(RiskAssessment, id=booking_id)
    booking.cancelled = True
    booking.save()
    return redirect('my_bookings')

from django.views.decorators.http import require_POST

@require_POST
def clear_resolved(request):
    # Get the current date and time
    now = timezone.now()

    # Delete cancelled bookings
    RiskAssessment.objects.filter(user=request.user, cancelled=True).delete()

    # Delete completed bookings (where the date and time are in the past)
    RiskAssessment.objects.filter(
        Q(date__lt=now.date()) | Q(date=now.date(), time__lte=now.time()),
        user=request.user
    ).delete()

    return redirect('my_bookings')

def about_us(request):
    return render(request, 'about_us.html')

from .forms import HealthTrackerForm


@login_required(login_url='/login/')
def health_tracker(request):
    if request.method == 'POST':
        form = HealthTrackerForm(request.POST)
        if form.is_valid():
            health_tracker = form.save(commit=False)
            health_tracker.user = request.user
            health_tracker.save()
            return redirect('health_tracker_success')
    else:
        form = HealthTrackerForm()
    return render(request, 'health_tracker.html', {'form': form})

def my_health(request):
    health_records = HealthTracker.objects.filter(user=request.user)
    return render(request, 'my_health.html', {'health_records': health_records})

from django.contrib.auth.mixins import UserPassesTestMixin
from django.urls import reverse_lazy
from .models import RiskAssessment
from .forms import RiskAssessmentAdminForm

# Admin views
class RiskAssessmentAdminListView(UserPassesTestMixin, generic.ListView):
    model = RiskAssessment
    template_name = 'risk_assessment_admin_list.html'

    def test_func(self):
        return self.request.user.is_staff

class RiskAssessmentAdminCreateView(UserPassesTestMixin, generic.CreateView):
    model = RiskAssessment
    form_class = RiskAssessmentAdminForm
    template_name = 'risk_assessment_admin_form.html'

    def test_func(self):
        return self.request.user.is_staff

class RiskAssessmentAdminUpdateView(UserPassesTestMixin, generic.UpdateView):
    model = RiskAssessment
    form_class = RiskAssessmentAdminForm
    template_name = 'risk_assessment_admin_form.html'

    def test_func(self):
        return self.request.user.is_staff

class RiskAssessmentAdminDeleteView(UserPassesTestMixin, generic.DeleteView):
    model = RiskAssessment
    template_name = 'risk_assessment_admin_confirm_delete.html'
    success_url = reverse_lazy('admin_risk_assessment_list')

    def test_func(self):
        return self.request.user.is_staff

def health_tracker_success(request):
    return render(request, 'health_tracker_success.html')

def admin_view(request):
    contact = Contact.objects.all()
    return render(request, 'admin_view.html', {'contact': contact})

def edit_admin_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    if request.method == 'POST':
        form = ContactForm(request.POST, instance=contact)
        if form.is_valid():
            form.save()
            return redirect('admin_view')
    else:
        form = ContactForm(instance=contact)
    return render(request, 'edit_admin_view.html', {'contact': contact})

def delete_admin_view(request, pk):
    contact = get_object_or_404(Contact, pk=pk)
    contact.delete()
    return redirect('admin_view')


