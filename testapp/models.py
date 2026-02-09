from django.contrib.auth.models import User
from django.contrib.contenttypes.fields import GenericForeignKey, GenericRelation
from django.contrib.contenttypes.models import ContentType
from django.db import models
from django.db.models import CASCADE


class AdvUser(models.Model):
    is_activated = models.BooleanField(
        default=False,
    )

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f'{self.user.username}'


class Spare(models.Model):
    name = models.CharField(max_length=30)

    notes = GenericRelation('Note', related_query_name='spare')

    def __str__(self):
        return f'{self.name}'



"""Новые наследующие модели"""
class Producer(Spare):
    spare_producer =  models.OneToOneField(Spare, on_delete=CASCADE, parent_link=True)
    producer_name = models.CharField(max_length=80)

    def __str__(self):
        return f'{self.producer_name}'


class Creator(Producer):
    procuder_creator =  models.OneToOneField(Producer, on_delete=CASCADE, parent_link=True)
    creator_name = models.CharField(max_length=80)

    def __str__(self):
        return f'{self.creator_name}'





"""Нормальные классы"""
class Machine(models.Model):
    name = models.CharField(max_length=30)
    spares = models.ManyToManyField(Spare, through='Kit',
                        through_fields=('machine', 'spare'))

    notes = GenericRelation('Note', related_query_name='machine')

    def __str__(self):
        return f'{self.creator_name}'


class Kit(models.Model):
    machine = models.ForeignKey(Machine, on_delete=CASCADE)
    spare = models.ForeignKey(Spare, on_delete=CASCADE)
    count = models.IntegerField()


class Note(models.Model):
    content = models.TextField()
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey(ct_field='content_type',
                                       fk_field='object_id')

"""Базовая модель"""
# class Message(models.Model):
#     content = models.TextField()
#     published = models.DateTimeField(auto_now_add=True, db_index=True)
#     name = models.CharField(max_length=20)
#     email = models.EmailField()
#
#     class Meta:
#         abstract = True
#         ordering = ['name']
#
#
"""Производная модель"""
# class PrivateMessage(Message):
#     user = models.ForeignKey(User, on_delete=models.CASCADE)
#     name = models.CharField(max_length=40)
#     email = None
#
#     class Meta(Message.Meta):
#         ordering = ['order', 'name']
