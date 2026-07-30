from django.db import models

class Instructor(models.Model):
    full_name = models.CharField(max_length=200, verbose_name="ФИО преподавателя")
    email = models.EmailField(verbose_name="Email")

    class Meta:
        verbose_name = "Преподаватель"
        verbose_name_plural = "Преподаватели"

    def __str__(self):
        return self.full_name


class Course(models.Model):
    title = models.CharField(max_length=255, verbose_name="Название курса")
    description = models.TextField(blank=True, verbose_name="Описание")
    price = models.DecimalField(max_digits=8, decimal_places=2, verbose_name="Цена")
    duration_hours = models.PositiveIntegerField(verbose_name="Длительность (часы)")
    instructor = models.ForeignKey(
        Instructor, 
        on_delete=models.CASCADE, 
        related_name='courses', 
        verbose_name="Преподаватель"
    )

    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"

    def __str__(self):
        return self.title


class Review(models.Model):
    author_name = models.CharField(max_length=100, verbose_name="Имя автора")
    rating = models.PositiveSmallIntegerField(verbose_name="Оценка")
    text = models.TextField(verbose_name="Текст отзыва")
    course = models.ForeignKey(
        Course, 
        on_delete=models.CASCADE, 
        related_name='reviews', 
        verbose_name="Курс"
    )
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Дата создания")

    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"

    def __str__(self):
        return f"Отзыв от {self.author_name} на курс {self.course.title}"
