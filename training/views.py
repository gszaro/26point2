from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.forms import PasswordChangeForm, UserCreationForm
from django.contrib.auth import update_session_auth_hash, login
from django.db import models
from django.db.models import Sum, Count
from .models import Workout
from .forms import WorkoutForm, ProfileForm, UserUpdateForm
import csv
from datetime import timedelta
from django.utils.timezone import now
import datetime


# --- Home Page ---
def home(request):
    return render(request, "training/home.html")


# --- Workout List ---
@login_required
def workout_list(request):
    workouts = Workout.objects.filter(user=request.user).order_by("-date")
    return render(request, "training/workout_list.html", {"workouts": workouts})


# --- Add Workout ---
@login_required
def add_workout(request):
    if request.method == "POST":
        form = WorkoutForm(request.POST)
        if form.is_valid():
            workout = form.save(commit=False)
            workout.user = request.user
            workout.save()
            messages.success(request, "Workout added successfully!")
            return redirect("workout_list")
    else:
        form = WorkoutForm()
    return render(request, "training/add_workout.html", {"form": form})


# --- Edit Workout ---
@login_required
def edit_workout(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    if request.method == "POST":
        form = WorkoutForm(request.POST, instance=workout)
        if form.is_valid():
            form.save()
            messages.success(request, "Workout updated successfully!")
            return redirect("workout_list")
    else:
        form = WorkoutForm(instance=workout)
    return render(request, "training/edit_workout.html", {"form": form})


# --- Delete Workout ---
@login_required
def delete_workout(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    if request.method == "POST":
        workout.delete()
        messages.success(request, "Workout deleted successfully!")
        return redirect("workout_list")
    return render(request, "training/delete_workout.html", {"workout": workout})


# --- Export Workouts to CSV ---
@login_required
def export_csv(request):
    workouts = Workout.objects.filter(user=request.user).order_by("-date")

    response = HttpResponse(content_type="text/csv")
    response["Content-Disposition"] = 'attachment; filename="workouts.csv"'

    writer = csv.writer(response)
    writer.writerow(["Date", "Workout Type", "Distance", "Duration", "Notes"])

    for workout in workouts:
        writer.writerow([
            workout.date,
            workout.workout_type,
            workout.distance,
            workout.duration,
            workout.notes or "",
        ])

    return response


# --- Workout Stats (Advanced) ---
@login_required
def stats(request):
    workouts = Workout.objects.filter(user=request.user).order_by("date")

    total_distance = sum(w.distance for w in workouts)
    total_workouts = workouts.count()
    avg_distance = round(total_distance / total_workouts, 2) if total_workouts else 0
    total_duration = sum((w.duration for w in workouts), timedelta())
    avg_time = total_duration / total_workouts if total_workouts else timedelta()

    avg_pace = (
        round(total_duration.total_seconds() / 60 / total_distance, 2)
        if total_distance > 0 else 0
    )

    # Workout breakdown (pie chart data)
    type_counts = (
        workouts.values("workout_type")
        .order_by()
        .annotate(count=models.Count("id"))
    )

    # Weekly mileage (last 8 weeks)
    today = now().date()
    start_date = today - datetime.timedelta(weeks=8)
    weekly_mileage = (
        workouts.filter(date__gte=start_date)
        .values("date__week")
        .annotate(weekly_distance=Sum("distance"))
        .order_by("date__week")
    )

    # PRs
    longest_run = workouts.order_by("-distance").first()
    fastest_pace = None
    if workouts:
        fastest_pace = min(
            (w.duration.total_seconds() / 60 / w.distance for w in workouts if w.distance > 0),
            default=None,
        )

    context = {
        "total_distance": round(total_distance, 2),
        "total_workouts": total_workouts,
        "avg_distance": avg_distance,
        "avg_time": str(avg_time),
        "avg_pace": avg_pace,
        "type_counts": type_counts,
        "workouts": workouts,
        "weekly_mileage": list(weekly_mileage),
        "longest_run": longest_run,
        "fastest_pace": round(fastest_pace, 2) if fastest_pace else None,
    }
    return render(request, "training/stats.html", context)


# --- Profile Page ---
@login_required
def profile(request):
    if request.method == "POST":
        if "update_profile" in request.POST:
            user_form = UserUpdateForm(request.POST, instance=request.user)
            profile_form = ProfileForm(
                request.POST, request.FILES, instance=request.user.profile
            )

            if user_form.is_valid() and profile_form.is_valid():
                user_form.save()
                profile_form.save()
                messages.success(request, "Profile updated successfully!")
                return redirect("profile")

        elif "change_password" in request.POST:
            password_form = PasswordChangeForm(user=request.user, data=request.POST)
            if password_form.is_valid():
                user = password_form.save()
                update_session_auth_hash(request, user)  # keep logged in
                messages.success(request, "Password updated successfully!")
                return redirect("profile")
            else:
                messages.error(request, "Please correct the errors below.")
    else:
        user_form = UserUpdateForm(instance=request.user)
        profile_form = ProfileForm(instance=request.user.profile)
        password_form = PasswordChangeForm(user=request.user)

    return render(
        request,
        "training/profile.html",
        {
            "user_form": user_form,
            "profile_form": profile_form,
            "password_form": password_form,
        },
    )


# --- Signup View ---
def signup(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)  # log them in right after signup
            messages.success(request, "Account created successfully!")
            return redirect("workout_list")
    else:
        form = UserCreationForm()
    return render(request, "registration/signup.html", {"form": form})

# --- Workout Detail ---
@login_required
def workout_detail(request, workout_id):
    workout = get_object_or_404(Workout, id=workout_id, user=request.user)
    return render(request, "training/workout_detail.html", {"workout": workout})