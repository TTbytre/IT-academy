from django.urls import path
from . import views

urlpatterns = [
    path("", views.course_list, name="course_list"),
    path("courses/new/", views.course_create, name="course_create"),
    path("courses/<int:pk>/", views.course_detail, name="course_detail"),
    path("courses/<int:pk>/edit/", views.course_edit, name="course_edit"),
    path("courses/<int:pk>/delete/", views.course_delete, name="course_delete"),
    path("students/<int:pk>/delete/", views.student_delete, name="student_delete"),
    path("accounts/register/", views.register, name="register"),
    path("courses/<int:pk>/delete/", views.course_delete, name="course_delete"),
    path("courses/<int:pk>/students/add/", views.student_add, name="student_add"),
    path("students/<int:student_pk>/delete/", views.student_delete, name="student_delete"),
    path("students/<int:student_pk>/edit/", views.student_edit, name="student_edit")
]
