from functools import wraps
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.core.paginator import Paginator
from django.db.models import Count, Q
from django.shortcuts import get_object_or_404, redirect, render
from .forms import CourseForm, RegisterForm, StudentForm
from .models import Course, Student


def staff_required(view_func):
    @login_required
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        if not (request.user.is_staff or request.user.is_superuser):
            raise PermissionDenied("Только администратор может выполнять это действие.")
        return view_func(request, *args, **kwargs)
    return _wrapped


def register(request):
    if request.user.is_authenticated:
        return redirect("course_list")

    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f"Аккаунт «{user.username}» успешно создан.")
            return redirect("course_list")
        messages.error(request, "Проверьте правильность заполнения формы регистрации.")
    else:
        form = RegisterForm()

    return render(request, "registration/register.html", {"form": form})


def course_list(request):
    query = request.GET.get("q", "").strip()
    courses_qs = Course.objects.annotate(students_count=Count("student")).order_by("-created_at")

    if query:
        courses_qs = courses_qs.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )

    paginator = Paginator(courses_qs, 2)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    context = {
        "courses": page_obj,
        "page_obj": page_obj,
        "query": query,
        "total_courses": Course.objects.count(),
        "total_students": Student.objects.count(),
    }
    return render(request, "academy/course_list.html", context)


def course_detail(request, pk):
    course = get_object_or_404(Course, pk=pk)
    student_form = StudentForm()
    return render(
        request,
        "academy/course_detail.html",
        {
            "course": course,
            "student_form": student_form,
        },
    )


@staff_required
def course_create(request):
    if request.method == "POST":
        form = CourseForm(request.POST, request.FILES)
        if form.is_valid():
            course = form.save()
            messages.success(request, f"Курс «{course.title}» успешно добавлен.")
            return redirect("course_list")
        messages.error(request, "Ошибка при добавлении курса. Проверьте поля формы.")
    else:
        form = CourseForm()

    return render(request, "academy/course_form.html", {"form": form, "title": "Добавить курс"})


@staff_required
def course_edit(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        form = CourseForm(request.POST, request.FILES, instance=course)
        if form.is_valid():
            course = form.save()
            messages.success(request, f"Курс «{course.title}» успешно изменён.")
            return redirect("course_detail", pk=course.pk)
        messages.error(request, "Ошибка при изменении курса. Проверьте поля формы.")
    else:
        form = CourseForm(instance=course)

    return render(request, "academy/course_form.html", {"form": form, "title": "Изменить курс"})


@staff_required
def course_delete(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        title = course.title
        course.delete()
        messages.success(request, f"Курс «{title}» успешно удалён.")
        return redirect("course_list")

    return render(request, "academy/course_confirm_delete.html", {"course": course})


@staff_required
def student_add(request, pk):
    course = get_object_or_404(Course, pk=pk)
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save(commit=False)
            student.course = course
            student.save()
            messages.success(request, f"Ученик «{student.full_name}» успешно добавлен на курс.")
            return redirect("course_detail", pk=course.pk)

        messages.error(request, "Не удалось записать ученика. Проверьте введённые данные.")
        return render(
            request,
            "academy/course_detail.html",
            {
                "course": course,
                "student_form": form,
            },
        )

    return redirect("course_detail", pk=course.pk)


@staff_required
def student_edit(request, student_pk):
    student = get_object_or_404(Student, pk=student_pk)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            student = form.save()
            messages.success(request, f"Данные ученика «{student.full_name}» успешно изменены.")
            return redirect("course_detail", pk=student.course.pk)
        messages.error(request, "Ошибка при изменении данных ученика.")
    else:
        form = StudentForm(instance=student)

    return render(
        request,
        "academy/student_form.html",
        {
            "form": form,
            "student": student,
            "course": student.course,
        },
    )


@staff_required
def student_delete(request, student_pk):
    student = get_object_or_404(Student, pk=student_pk)
    course_pk = student.course.pk
    if request.method == "POST":
        name = student.full_name
        student.delete()
        messages.success(request, f"Ученик «{name}» успешно удалён.")
    return redirect("course_detail", pk=course_pk)
