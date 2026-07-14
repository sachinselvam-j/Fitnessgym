from django.contrib import admin
from .models import MembershipBooking


@admin.register(MembershipBooking)
class MembershipBookingAdmin(admin.ModelAdmin):
    list_display = ("name", "phone", "plan", "booked_at")
    list_filter = ("plan", "booked_at")
    search_fields = ("name", "phone")
