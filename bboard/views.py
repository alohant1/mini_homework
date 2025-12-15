from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from django.urls import reverse_lazy
from django.views.generic import CreateView

from bboard.forms import BbForm
from bboard.models import Bb, Rubric


def index(request):
    # template = loader.get_template('index.html')
    bbs = Bb.objects.all()
    context = {'bbs': bbs}

    # return HttpResponse(template.render(context, request))
    return render(request, 'index.html', context)

def left_sidebar(request):
    bbs = Bb.objects.all()
    context = {'bbs': bbs}

    return render(request, 'left-sidebar.html', context)

def right_sidebar(request):
    bbs = Bb.objects.all()
    context = {'bbs': bbs}

    return render(request, 'right-sidebar.html', context)

def no_sidebar(request):
    bbs = Bb.objects.all()
    context = {'bbs': bbs}

    return render(request, 'no-sidebar.html', context)

