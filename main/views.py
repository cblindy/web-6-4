from django.shortcuts import render
from django.db.models import Count, Avg, Max, Min
from .models import Student, Course, Enrollment


def stats_view(request):
	total_students = Student.objects.count()
	avg_age = Student.objects.aggregate(Avg("age"))["age__avg"]
	max_age = Student.objects.aggregate(Max("age"))["age__max"]
	min_age = Student.objects.aggregate(Min("age"))["age__min"]

	popular_courses = (
		Course.objects.annotate(num_students=Count("enrollments"))
		.order_by("-num_students")[:5]
	)

	context = {
		"total_students": total_students,
		"avg_age": avg_age,
		"max_age": max_age,
		"min_age": min_age,
		"popular_courses": popular_courses,
	}
	return render(request, "main/stats.html", context)


def filter_students(request):
	# выборка студентов старше 20 лет
	students = Student.objects.filter(age__gt=20).order_by("name")
	return render(request, "main/students_filtered.html", {"students": students})


def course_students(request, course_id):
	course = Course.objects.get(pk=course_id)
	students = Student.objects.filter(enrollments__course=course)
	return render(request, "main/course_students.html", {"course": course, "students": students})
