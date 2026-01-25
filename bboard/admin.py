from django.contrib import admin

from bboard.models import Bb, Rubric, Tasks


class BbAdmin(admin.ModelAdmin):
    list_display = ('title', 'content', 'price', 'published', 'rubric')
    list_display_links = ('title', 'content')
    search_fields = ('title', 'content')


class TaskAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'given_to',
                    'is_complete', 'published', 'deadline')
    list_display_links = ('name', 'deadline')
    search_fields = ('name', 'given_to', 'deadline')

admin.site.register(Bb, BbAdmin)
admin.site.register(Rubric)
admin.site.register(Tasks, TaskAdmin)
