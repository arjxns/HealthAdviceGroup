from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
import uuid

class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    instance.profile.save()



from django.utils import timezone

class RiskAssessment(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    first_name = models.CharField(max_length=30)
    last_name = models.CharField(max_length=30)
    email = models.EmailField()
    phone_number = models.CharField(max_length=11, null=True)
    date = models.DateField()
    time = models.TimeField()
    booking_reference = models.CharField(max_length=36, editable=False)
    cancelled = models.BooleanField(default=False)  # new field to track if booking is cancelled

    def save(self, *args, **kwargs):
        if not self.booking_reference:
            self.booking_reference = str(uuid.uuid4())
        super().save(*args, **kwargs)

    def is_completed(self):
        now = timezone.now()
        return self.date < now.date() or (self.date == now.date() and self.time <= now.time())

    def can_cancel(self):
        # Allow cancellation if the booking date is more than one day in the future
        return self.date > timezone.now().date() + timezone.timedelta(days=1)

    def cancel(self):
        # Delete the booking
        self.delete()

    def get_status(self):
        now = timezone.now()
        time_difference = self.date - now.date()
        if self.cancelled:
            return 'Cancelled'
        elif self.is_completed and (self.date < now.date() or (self.date == now.date() and self.time <= now.time())):
            return 'Completed'
        elif time_difference.total_seconds() <= 86400:  # 86400 seconds = 24 hours
            return 'Too late to cancel'
        else:
            return 'Upcoming'


class Contact(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number = models.CharField(max_length=11)
    message = models.TextField()

    def __str__(self):
        return self.first_name


class HealthTracker(models.Model):
    SYMPTOM_CHOICES = [
        ('headache', 'Headache'),
        ('fever', 'Fever'),
        ('cough', 'Cough'),
        ('nausea', 'Nausea'),
        ('fatigue', 'Fatigue'),
        ('dizziness', 'Dizziness'),
        ('sore_throat', 'Sore Throat'),
        ('shortness_of_breath', 'Shortness of Breath'),
        ('mental_health', 'Mental Health'),
        ('abdominal_pain', 'Abdominal Pain'),
        ('chest_pain', 'Chest Pain'),
        ('joint_pain', 'Joint Pain'),
        ('muscle_pain', 'Muscle Pain'),
        ('skin_rash', 'Skin Rash'),
        ('other', 'Other'),
    ]

    BODY_PART_CHOICES = [
        ('head', 'Head'),
        ('chest', 'Chest'),
        ('arm', 'Arm'),
        ('stomach', 'Stomach'),
        ('legs', 'Legs'),
        ('back', 'Back'),
        ('neck', 'Neck'),
        ('shoulder', 'Shoulder'),
        ('knee', 'Knee'),
        ('foot', 'Foot'),
        ('other', 'Other'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    symptom = models.CharField(max_length=50, choices=SYMPTOM_CHOICES)
    other_symptom = models.CharField(max_length=200, blank=True, null=True)
    severity = models.IntegerField(choices=[(i, i) for i in range(1, 11)])
    body_part = models.CharField(max_length=50, choices=BODY_PART_CHOICES)
    other_body_part = models.CharField(max_length=200, blank=True, null=True)
    submission_time = models.DateTimeField(auto_now_add=True)