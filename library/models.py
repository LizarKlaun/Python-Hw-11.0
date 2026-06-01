from django.db import models


class Reader(models.Model):
    first_name = models.CharField("Ім'я", max_length=50)
    last_name = models.CharField("Прізвище", max_length=50)
    phone = models.CharField("Телефон", max_length=20)
    email = models.EmailField("Email")
    registration_date = models.DateField("Дата запису")

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Book(models.Model):
    title = models.CharField("Назва книги", max_length=200)
    author = models.CharField("Автор", max_length=100)
    publish_year = models.IntegerField("Рік видання")
    genre = models.CharField("Жанр", max_length=100)
    publisher = models.CharField("Видавництво", max_length=100)

    is_available = models.BooleanField(
        "У наявності",
        default=True
    )

    reader = models.ForeignKey(
        Reader,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="books"
    )

    def __str__(self):
        return self.title