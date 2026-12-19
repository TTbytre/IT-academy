from django.db import models


class Course(models.Model):
    title = models.CharField("Название курса", max_length=200)
    description = models.TextField("Описание", blank=True)
    duration_weeks = models.PositiveIntegerField("Длительность (недель)", default=4)
    image = models.ImageField("Обложка курса", upload_to="courses/", blank=True, null=True)
    created_at = models.DateTimeField("Дата создания", auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"

    def __str__(self):
        return self.title


class Student(models.Model):
    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        verbose_name="Курс",
    )
    full_name = models.CharField("ФИО ученика", max_length=200)
    email = models.EmailField("Email", blank=True)
    enrolled_at = models.DateTimeField("Дата записи", auto_now_add=True)

    class Meta:
        ordering = ["full_name"]
        verbose_name = "Ученик"
        verbose_name_plural = "Ученики"

    def __str__(self):
        return self.full_name
