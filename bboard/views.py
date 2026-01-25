from django.core.paginator import Paginator
from django.db.models import Count
from django.shortcuts import render, redirect
from django.http import HttpResponse
from django.template import loader
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, UpdateView, DeleteView

from bboard.forms import BbForm, TasksFormSet, TasksForm
from bboard.models import Bb, Rubric, Tasks


def index(request):
    tphs = Tasks.objects.all()

    context = {'tphs': tphs}
    return render(request, 'index.html', context)


def left_sidebar(request):
    if request.method == 'POST':
        formset = TasksFormSet(request.POST)
        if formset.is_valid():
            formset.save(commit=False)
            for form in formset:
                if form.cleaned_data:
                    rubric = form.save(commit=False)
                    if rubric in formset.deleted_objects:
                        rubric.delete()
                    else:
                        if form['ORDER'].data:
                            rubric.order = form['ORDER'].data
                        rubric.save()


            return redirect('tph:index')
    else:
        formset = TasksFormSet()
    context = {'formset': formset}
    return render(request, 'left-sidebar.html', context)


def right_sidebar(request):
    if request.method == 'POST':
        formset = TasksFormSet(request.POST)
        if formset.is_valid():
            formset.save(commit=False)
            for form in formset:
                if form.cleaned_data:
                    rubric = form.save(commit=False)
                    if rubric in formset.deleted_objects:
                        rubric.delete()
                    else:
                        if form['ORDER'].data:
                            rubric.order = form['ORDER'].data
                        rubric.save()


            return redirect('tph:index')
    else:
        formset = TasksFormSet()
    context = {'formset': formset}
    return render(request, 'right-sidebar.html', context)

def no_sidebar(request):
    if request.method == 'POST':
        formset = TasksFormSet(request.POST)
        if formset.is_valid():
            formset.save(commit=False)
            for form in formset:
                if form.cleaned_data:
                    rubric = form.save(commit=False)
                    if rubric in formset.deleted_objects:
                        rubric.delete()
                    else:
                        if form['ORDER'].data:
                            rubric.order = form['ORDER'].data
                        rubric.save()


            return redirect('tph:index')
    else:
        formset = TasksFormSet()
    context = {'formset': formset}
    return render(request, 'no-sidebar.html', context)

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
