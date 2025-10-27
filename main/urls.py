from django.urls import path
from main import views

urlpatterns = [
	path("stats/", views.stats_view, name="stats"),
	path("students/filtered/", views.filter_students, name="filter_students"),
	path("courses/<int:course_id>/students/", views.course_students, name="course_students"),
]
