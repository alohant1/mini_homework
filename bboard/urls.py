from django.urls import path

from bboard.views import index, left_sidebar, right_sidebar, no_sidebar

app_name = 'tph'

urlpatterns = [
    path('lbar/', left_sidebar, name='left-sidebar'),
    path('rbar/', right_sidebar, name='right-sidebar'),
    path('nbar/', no_sidebar, name='no-sidebar'),
    path('', index, name='index'),

]
