from django import forms
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from django.utils.safestring import mark_safe  
from datetime import timedelta
from .models import Workout, Profile


# --- Custom Duration Input (Hours, Minutes, Seconds) ---
class DurationInput(forms.MultiWidget):
    def __init__(self, attrs=None):
        widgets = [
            forms.NumberInput(attrs={
                "min": 0, "class": "form-control", "style": "width:100px;", "placeholder": "0"
            }),
            forms.NumberInput(attrs={
                "min": 0, "max": 59, "class": "form-control", "style": "width:100px;", "placeholder": "0"
            }),
            forms.NumberInput(attrs={
                "min": 0, "max": 59, "class": "form-control", "style": "width:100px;", "placeholder": "0"
            }),
        ]
        super().__init__(widgets, attrs)

    def decompress(self, value):
        if value:
            total_seconds = int(value.total_seconds())
            hours = total_seconds // 3600
            minutes = (total_seconds % 3600) // 60
            seconds = total_seconds % 60
            return [hours, minutes, seconds]
        return [0, 0, 0]

    def render(self, name, value, attrs=None, renderer=None):
        if value is None:
            value = [0, 0, 0]
        else:
            value = self.decompress(value)

        # Render each widget with labels
        rendered_widgets = [
            f"<div class='text-center'><label>Hours</label>{self.widgets[0].render(name + '_0', value[0], attrs, renderer)}</div>",
            f"<div class='text-center'><label>Minutes</label>{self.widgets[1].render(name + '_1', value[1], attrs, renderer)}</div>",
            f"<div class='text-center'><label>Seconds</label>{self.widgets[2].render(name + '_2', value[2], attrs, renderer)}</div>",
        ]
        # ✅ mark_safe prevents Django from escaping the HTML
        return mark_safe(f"<div class='d-flex gap-3'>{''.join(rendered_widgets)}</div>")


class DurationField(forms.MultiValueField):
    widget = DurationInput

    def __init__(self, *args, **kwargs):
        fields = [
            forms.IntegerField(min_value=0, required=False),
            forms.IntegerField(min_value=0, max_value=59, required=False),
            forms.IntegerField(min_value=0, max_value=59, required=False),
        ]
        super().__init__(fields, *args, **kwargs)

    def compress(self, data_list):
        if data_list:
            hours, minutes, seconds = [int(x or 0) for x in data_list]
            return timedelta(hours=hours, minutes=minutes, seconds=seconds)
        return timedelta(0)


# --- Workout Form ---
class WorkoutForm(forms.ModelForm):
    duration = DurationField(label="Duration")

    class Meta:
        model = Workout
        fields = ["workout_type", "distance", "duration", "date", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date", "class": "form-control"}),
            "workout_type": forms.Select(attrs={"class": "form-control"}),
            "distance": forms.NumberInput(attrs={"class": "form-control", "step": "0.01"}),
            "notes": forms.Textarea(attrs={"class": "form-control", "rows": 3}),
        }

    def clean_distance(self):
        distance = self.cleaned_data.get("distance")
        if distance is None or distance <= 0:
            raise ValidationError("Distance must be greater than zero.")
        return distance

    def clean_duration(self):
        duration = self.cleaned_data.get("duration")
        if duration is None or duration.total_seconds() <= 0:
            raise ValidationError("Duration must be greater than zero.")
        return duration


# --- Profile Form ---
class ProfileForm(forms.ModelForm):
    """Update bio and profile picture"""
    class Meta:
        model = Profile
        fields = ["bio", "profile_picture"]


# --- User Update Form ---
class UserUpdateForm(forms.ModelForm):
    """Update first name, last name, and email of the User"""
    class Meta:
        model = User
        fields = ["first_name", "last_name", "email"]
        widgets = {
            "first_name": forms.TextInput(attrs={"class": "form-control"}),
            "last_name": forms.TextInput(attrs={"class": "form-control"}),
            "email": forms.EmailInput(attrs={"class": "form-control"}),
        }
