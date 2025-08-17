from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator
from django.db.models.signals import post_save
from django.dispatch import receiver


class Workout(models.Model):
    WORKOUT_CHOICES = [
        ("run", "Run"),
        ("bike", "Bike"),
        ("swim", "Swim"),
        ("strength", "Strength"),
        ("other", "Other"),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    workout_type = models.CharField(max_length=20, choices=WORKOUT_CHOICES)
    distance = models.FloatField(
        validators=[MinValueValidator(0.01)], help_text="Distance in miles/km"
    )
    duration = models.DurationField(help_text="Format: HH:MM:SS")
    date = models.DateField()
    notes = models.TextField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username} - {self.workout_type} on {self.date}"


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    bio = models.TextField(blank=True, null=True)
    profile_picture = models.ImageField(upload_to="profile_pics/", blank=True, null=True)

    def __str__(self):
        return f"Profile of {self.user.username}"


# --- Signals to auto-create and update Profile ---
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)

@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, "profile"):
        instance.profile.save()
