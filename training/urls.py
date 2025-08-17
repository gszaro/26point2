from django.urls import path
from . import views

urlpatterns = [
    path("", views.workout_list, name="workout_list"),
    path("add/", views.add_workout, name="add_workout"),
    path("<int:workout_id>/", views.workout_detail, name="workout_detail"),  # NEW
    path("edit/<int:workout_id>/", views.edit_workout, name="edit_workout"),
    path("delete/<int:workout_id>/", views.delete_workout, name="delete_workout"),
    path("export/", views.export_csv, name="export_csv"),
    path("stats/", views.stats, name="stats"),
    path("profile/", views.profile, name="profile"),
]
