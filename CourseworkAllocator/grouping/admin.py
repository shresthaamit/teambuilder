from django.contrib import admin
from .models import *
# Register your models here.
# admin.py



class GroupInline(admin.TabularInline):
    model = Group
    extra = 0   # Do not show empty extra rows
    readonly_fields = ('label', 'members')  # Optional: prevent editing
    can_delete = False  # Optional: prevent deleting


@admin.register(GroupSet)
class GroupSetAdmin(admin.ModelAdmin):
    list_display = ('section',)
    search_fields = ('section',)
    inlines = [GroupInline]
