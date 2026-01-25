from django.contrib.auth.models import User
from django.db import models
from django.db.models import CASCADE


class Rubric(models.Model):
    name = models.CharField(
        max_length=20,
        db_index=True,
        verbose_name='Название'
    )

    class Meta:
        verbose_name = 'Рубрика'
        verbose_name_plural = 'Рубрики'
        ordering = ('name', )

    def __str__(self):
        return self.name


class Bb(models.Model): #Таблица в базе данных (модель)
    title = models.CharField(
        max_length=50,
        verbose_name='Товар',

    )

    content = models.TextField(
        null=True,
        blank=True,
        verbose_name='Описание',
    )

    price = models.FloatField(
        null=True,
        blank=True,
        verbose_name='Цена',
    )

    published = models.DateTimeField(
        auto_now_add=True,
        db_index=True,
        verbose_name='Опубликовано'
    )

    rubric = models.ForeignKey(
        'Rubric',
        null=True,
        on_delete=models.PROTECT,
        verbose_name='Рубрика'
    )

    def __str__(self):
        return f'Объявление: {self.title}'

    class Meta:
        verbose_name = 'Объявление',
        verbose_name_plural = 'Объявления',
        ordering = ['-published']


class Tasks(models.Model):
    name = models.CharField(max_length=80, db_index=True,
                            verbose_name='Название задачи')
    description = models.TextField(null=True, blank=True, verbose_name='Описание')
    given_to = models.ForeignKey(User, on_delete=CASCADE, blank=True,
                                 null=True, verbose_name='Выдана')
    is_complete = models.BooleanField(null=False, editable=True,
                                      verbose_name='Статус')
    published = models.DateTimeField(auto_now_add=True, db_index=True,
                                     verbose_name='Опубликовано',)
    deadline = models.DateTimeField(db_index=True, verbose_name='Дедлайн')

    class Meta:
        verbose_name = 'Задачи'
        verbose_name_plural = 'Задачи'
        ordering = ('deadline', 'name')

    def __str__(self):
        return self.name
