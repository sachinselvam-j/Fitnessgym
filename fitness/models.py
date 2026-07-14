from django.db import models


class MembershipBooking(models.Model):
    PLAN_CHOICES = [
        ("basic", "Basic"),
        ("standard", "Standard"),
        ("premium", "Premium"),
    ]

    name = models.CharField(max_length=120)
    phone = models.CharField(max_length=20)
    plan = models.CharField(max_length=20, choices=PLAN_CHOICES)
    booked_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-booked_at"]

    def __str__(self):
        return f"{self.name} - {self.get_plan_display()}"
