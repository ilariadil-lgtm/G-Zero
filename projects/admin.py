from django.contrib import admin
from .models import Project, ProjectPhase, Material, TimeLog


class ProjectPhaseInline(admin.TabularInline):
    model = ProjectPhase
    extra = 1


class MaterialInline(admin.TabularInline):
    model = Material
    extra = 1


class TimeLogInline(admin.TabularInline):
    model = TimeLog
    extra = 1


@admin.register(Project)
class ProjectAdmin(admin.ModelAdmin):
    list_display = ('title', 'client', 'deadline', 'status', 'is_overdue')
    list_filter = ('status', 'client')
    search_fields = ('title', 'client')
    inlines = [ProjectPhaseInline, MaterialInline, TimeLogInline]
    prepopulated_fields = {'slug': ('title',)}


@admin.register(ProjectPhase)
class ProjectPhaseAdmin(admin.ModelAdmin):
    list_display = ('project', 'name', 'is_completed', 'order')
    list_filter = ('project', 'is_completed')


@admin.register(Material)
class MaterialAdmin(admin.ModelAdmin):
    list_display = ('project', 'name', 'icon_class')


@admin.register(TimeLog)
class TimeLogAdmin(admin.ModelAdmin):
    list_display = ('project', 'date', 'hours')
    list_filter = ('project', 'date')
