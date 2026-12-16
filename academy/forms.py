from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Course, Student


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description", "duration_weeks", "image"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Например: Python и Django"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Краткое описание курса"}),
            "duration_weeks": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["full_name", "email"]
        widgets = {
            "full_name": forms.TextInput(attrs={"class": "form-control", "placeholder": "Имя и фамилия ученика"}),
            "email": forms.EmailInput(attrs={"class": "form-control", "placeholder": "student@example.com"}),
        }



class RegisterForm(UserCreationForm):
    email = forms.EmailField(
        label="Email",
        required=True,
        widget=forms.EmailInput(attrs={"class": "form-control", "placeholder": "student@example.com"}),
    )

    class Meta:
        model = User
        fields = ["username", "email"]
        widgets = {
            "username": forms.TextInput(attrs={"class": "form-control", "placeholder": "Придумайте логин"}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field_name in ("password1", "password2"):
            if field_name in self.fields:
                self.fields[field_name].widget.attrs.update({
                    "class": "form-control",
                    "placeholder": "Введите пароль",
                })

class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["title", "description", "duration_weeks", "image"]
        widgets = {
            "title": forms.TextInput(attrs={"class": "form-control", "placeholder": "Например: Python и Django"}),
            "description": forms.Textarea(attrs={"class": "form-control", "rows": 4, "placeholder": "Краткое описание курса"}),
            "duration_weeks": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
            "image": forms.ClearableFileInput(attrs={"class": "form-control"}),
        }
