from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from django.contrib.auth import password_validation
import re
from .models import Profile, RiskAssessment, Contact
import datetime
from django.forms.widgets import EmailInput, DateTimeInput, DateInput, TimeInput
from datetime import timedelta
from django.utils import timezone
from django import forms
from django.utils import timezone
from .models import HealthTracker


class RegistrationForm(UserCreationForm):
    email = forms.EmailField(max_length=200, help_text = 'Required')

    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'password1', 'password2', )

class LoginForm(forms.Form):
    username_or_email = forms.CharField(max_length=255, widget=forms.TextInput(attrs={'placeholder': 'Username or Email', 'class': 'form-control'}))
    password = forms.CharField(widget=forms.PasswordInput(attrs={'placeholder': 'Password', 'class': 'form-control'}))
    remember_me = forms.BooleanField(required=False, widget=forms.CheckboxInput(attrs={'class': 'form-check-input'}))


class RiskAssessmentForm(forms.ModelForm):
    first_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs={'class': 'form-control disabled-field', 'placeholder': 'First Name', 'autocomplete': 'off', 'readonly': 'readonly'}))
    last_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs={'class': 'form-control disabled-field', 'placeholder': 'Last Name', 'autocomplete': 'off', 'readonly': 'readonly'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control disabled-field', 'placeholder': 'Email', 'autocomplete': 'off', 'readonly': 'readonly'}))
    phone_number = forms.CharField(max_length=11, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}))
    date = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    time = forms.TimeField(widget=forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}))

    class Meta:
        model = RiskAssessment
        fields = ['first_name', 'last_name', 'email', 'phone_number', 'date', 'time']

    def __init__(self, *args, **kwargs):
        self.user = kwargs.pop('user', None)
        super(RiskAssessmentForm, self).__init__(*args, **kwargs)
        if self.user:
            self.fields['first_name'].initial = self.user.first_name
            self.fields['first_name'].disabled = True
            self.fields['last_name'].initial = self.user.last_name
            self.fields['last_name'].disabled = True
            self.fields['email'].initial = self.user.email
            self.fields['email'].disabled = True

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email != self.user.email:
            raise ValidationError("The email must match the email of the logged-in user.")
        return email

    def clean(self):
        cleaned_data = super().clean()

        user = self.user
        date = cleaned_data.get('date')
        time = cleaned_data.get('time')

        # Get the last non-cancelled booking of the user
        last_booking = RiskAssessment.objects.filter(user=user, cancelled=False).order_by('-date').first()

        # Check if the user has booked an assessment within the last two weeks
        if last_booking and date < last_booking.date + timedelta(weeks=2):
            raise forms.ValidationError('You cannot book another assessment within two weeks of your last non-cancelled booking or book a date that has already passed.')

        # Check if the date and time has already been booked by a non-cancelled booking
        if RiskAssessment.objects.filter(date=date, time=time, cancelled=False).exists():
            raise forms.ValidationError('This date and time has already been booked. Please choose a new date or time.')

class ContactForm(forms.ModelForm):
    class Meta:
        model = Contact
        fields = '__all__'

    def clean_phone_number(self):
        phone_number = self.cleaned_data.get('phone_number')

        # Check if the phone_number has exactly 11 digits
        if phone_number and not phone_number.isdigit() or len(phone_number) != 11:
            raise ValidationError('Phone number must be exactly 11 digits.')

        return phone_number

from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

# forms.py
from django import forms
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

class UserUpdateForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

    def clean_username(self):
        username = self.cleaned_data.get('username')
        if User.objects.filter(username=username).exclude(pk=self.instance.pk).exists():
            raise ValidationError('Username already exists. Please choose a different one.')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exclude(pk=self.instance.pk).exists():
            raise ValidationError('Email already in use. Please choose a different one.')
        return email

class HealthTrackerForm(forms.ModelForm):
    class Meta:
        model = HealthTracker
        fields = ['symptom', 'other_symptom', 'severity', 'body_part', 'other_body_part']


class RiskAssessmentAdminForm(forms.ModelForm):
    user = forms.ModelChoiceField(queryset=User.objects.all(), empty_label="Select User", widget=forms.Select(attrs={'class': 'form-control'}))
    first_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'First Name', 'autocomplete': 'off'}))
    last_name = forms.CharField(max_length=30, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Last Name', 'autocomplete': 'off'}))
    email = forms.EmailField(widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'Email', 'autocomplete': 'off'}))
    phone_number = forms.CharField(max_length=11, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Phone Number'}))
    date = forms.DateField(widget=forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}))
    time = forms.TimeField(widget=forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}))

    class Meta:
        model = RiskAssessment
        fields = ['user', 'first_name', 'last_name', 'email', 'phone_number', 'date', 'time']