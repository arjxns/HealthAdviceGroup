from django.contrib import admin
from .models import RiskAssessment, Contact, HealthTracker

class RiskAssessmentAdmin(admin.ModelAdmin):
    list_display = ['id', 'get_user', 'get_first_name', 'get_last_name', 'booking_reference', 'get_email', 'phone_number', 'date', 'time',  'get_status']

    def get_user(self, obj):
        return obj.user.username
    get_user.short_description = 'User'  # Sets column header

    def get_first_name(self, obj):
        return obj.user.first_name
    get_first_name.short_description = 'First Name'  # Sets column header

    def get_last_name(self, obj):
        return obj.user.last_name
    get_last_name.short_description = 'Last Name'

    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'

    def get_queryset(self, request):
        qs = super().get_queryset(request)
        return qs.filter(cancelled=False)

    def get_status(self, obj):
        return obj.get_status()
    get_status.short_description = 'Status'  # Sets column header

admin.site.register(RiskAssessment, RiskAssessmentAdmin)

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['id', 'first_name', 'last_name', 'email', 'phone_number', 'message']

class HealthTrackerAdmin(admin.ModelAdmin):
    list_display = ('get_user_id', 'get_first_name', 'get_last_name', 'get_email', 'symptom', 'body_part', 'other_body_part', 'severity', 'other_symptom', 'get_date', 'get_time')
    search_fields = ['user__username', 'other_symptom']
    list_filter = ('submission_time',)

    def get_user_id(self, obj):
        return obj.user.id
    get_user_id.short_description = 'User ID'  # Sets column header

    def get_first_name(self, obj):
        return obj.user.first_name
    get_first_name.short_description = 'First Name'  # Sets column header

    def get_last_name(self, obj):
        return obj.user.last_name
    get_last_name.short_description = 'Last Name'  # Sets column header

    def get_email(self, obj):
        return obj.user.email
    get_email.short_description = 'Email'  # Sets column header

    def get_date(self, obj):
        return obj.submission_time.date()
    get_date.short_description = 'Date'  # Sets column header

    def get_time(self, obj):
        return obj.submission_time.time()
    get_time.short_description = 'Time'  # Sets column header
admin.site.register(HealthTracker, HealthTrackerAdmin)