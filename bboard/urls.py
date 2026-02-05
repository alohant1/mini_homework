from django.urls import path

from bboard.views import (index, left_sidebar, right_sidebar,
                          no_sidebar, TpDetailView, TpUpdateView,
                          TpDeleteView, CreateTask, assign, get_task)

app_name = 'tph'

urlpatterns = [
    path('lbar/', left_sidebar, name='left-sidebar'),
    path('rbar/', right_sidebar, name='right-sidebar'),
    path('nbar/', no_sidebar, name='no-sidebar'),

    path('assign/', assign, name='assign'),
    path('get_task/<int:pk>', get_task, name='get_task'),
    path('', index, name='index'),

    path('detail/<int:pk>/', TpDetailView.as_view(), name='detail'),
    path('update/<int:pk>', TpUpdateView.as_view(), name='update'),
    path('delete/<int:pk>', TpDeleteView.as_view(), name='delete'),
    path('add/', CreateTask.as_view(), name='add'),
]
