from django.contrib import admin
from .models import Workout, Profile


@admin.register(Workout)
class WorkoutAdmin(admin.ModelAdmin):
    list_display = ("user", "workout_type", "distance", "duration", "date")
    list_filter = ("workout_type", "date")
    search_fields = ("user__username", "notes")


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "bio")
    search_fields = ("user__username",)
