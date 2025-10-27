from django.contrib import admin
from .models import Student, Course, Enrollment


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
	list_display = ("id", "name", "age", "email")


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
	list_display = ("id", "title")


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
	list_display = ("id", "student", "course", "enrolled_at")
