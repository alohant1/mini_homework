from django.urls import path

from bboard.views import index, left_sidebar, right_sidebar, no_sidebar

urlpatterns = [
    path('', index, name='index'),
    path('', left_sidebar, name='left-sidebar'),
    path('', right_sidebar, name='right-sidebar'),
    path('', no_sidebar, name='no-sidebar'),
]
