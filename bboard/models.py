from django.db import models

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


class Human(models.Model):
    name = models.CharField('Имя', max_length=50)
    vallet_size = models.PositiveIntegerField('Размер кошелька', default=0)

    def __str__(self):
        return f'Человеки: {self.name}'

    class Meta:
        verbose_name = 'Человеки',
        verbose_name_plural = 'Человеки',


class Child(models.Model):
    name = models.CharField('Имя', max_length=50)
    parent = models.ForeignKey(Human, verbose_name='Родитель', on_delete=models.CASCADE)

    def __str__(self):
        return f'Дети: {self.name}'

    class Meta:
        verbose_name = 'Дети',
        verbose_name_plural = 'Дети',


class Kiosk(models.Model):
    name = models.CharField('Имя', max_length=50)
    location = models.CharField('Местоположения', max_length=100)
    menu = models.ManyToManyField('IceCream', verbose_name='Мороженое')

    def __str__(self):
        return f'Киоск: {self.name}'

    class Meta:
        verbose_name = 'Киоск',
        verbose_name_plural = 'Киоск',


class IceCream(models.Model):
    name = models.CharField('Имя', max_length=50)
    location = models.ManyToManyField(Kiosk, verbose_name='Место продажи')

    def __str__(self):
        return f'Мороженое: {self.name}'

    class Meta:
        verbose_name = 'Мороженое',
        verbose_name_plural = 'Мороженое',
