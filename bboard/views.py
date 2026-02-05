from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Count
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView

from bboard.forms import BbForm, TasksFormSet, TasksForm, AssignFormSet
from bboard.models import Bb, Rubric, Tasks


def index(request):
    tphs = Tasks.objects.all()

    username = request.user.username
    context = {'tphs': tphs, 'username': username}
    return render(request, 'index.html', context)

@login_required
def get_task(request, pk):
    request.method = 'POST'
    if request.method == 'POST':
        Tasks.objects.filter(pk=pk).update(given_to = request.user)
        return redirect('tph:index')
    else:
        return HttpResponse('Лол')




# def get_tasks(request):
#     tphs = Tasks.objects.all()
#
#     username = request.user.username
#     context = {'tphs': tphs, 'username': username}
#     return render(request, 'get_tasks.html', context)

def check_request(request):
    if request.method == 'POST':
        formset = TasksFormSet(request.POST)
        if formset.is_valid():
            formset.save(commit=False)
            for form in formset:
                if form.cleaned_data:
                    task = form.save(commit=False)
                    if task in formset.deleted_objects:
                        task.delete()
                    else:
                        task.save()
            return redirect('tph:index')

    else:
        return request

def left_sidebar(request):

    formset = TasksFormSet()
    context = {'formset': formset}
    check_request(request)

    return render(request, 'left-sidebar.html', context)


def right_sidebar(request):
    formset = TasksFormSet()
    context = {'formset': formset}
    check_request(request)

    return render(request, 'right-sidebar.html', context)

def no_sidebar(request):
    formset = TasksFormSet()
    context = {'formset': formset}
    check_request(request)

    return render(request, 'no-sidebar.html', context)

def assign(request):
    if request.method == 'POST':
        formset = AssignFormSet(request.POST)
        if formset.is_valid():
            formset.save(commit=False)
            for form in formset:
                if form.cleaned_data:
                    task = form.save(commit=False)
                    if task in formset.deleted_objects:
                        task.delete()
                    else:
                        task.save()
            return redirect('tph:index')

    else:
        formset = AssignFormSet()
    context = {'formset': formset}
    return render(request, 'bboard/assign.html', context)



# Классы
class TpDetailView(DetailView):
    model = Tasks
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class TpUpdateView(UpdateView):
    model = Tasks
    template_name = 'bboard/tasks_form.html'
    form_class = TasksForm
    success_url = '/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class TpDeleteView(DeleteView):
    model = Tasks
    success_url = '/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context


class CreateTask(CreateView):
    template_name = 'add.html'
    form_class = TasksForm
    success_url = '/'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        return context
