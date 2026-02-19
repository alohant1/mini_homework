from django.forms import ModelForm
from django.forms.models import modelformset_factory

from bboard.models import Bb, Tasks


class BbForm(ModelForm):
    class Meta:
        model = Bb
        fields = ('title', 'content', 'price', 'rubric')


class TasksForm(ModelForm):
    class Meta:
        model = Tasks
        fields = ('name', 'description', 'given_to', 'is_complete', 'deadline')


TasksFormSet = modelformset_factory(
    Tasks,
    fields=('name', 'description', 'deadline', 'is_complete'),
    can_order=True,
)


AssignFormSet = modelformset_factory(
    Tasks,
    fields=('name', 'given_to', 'is_complete'),
    can_delete= True
)
