from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import (
    ListView, DetailView, CreateView, UpdateView, DeleteView
)
from django.urls import reverse_lazy
from django.utils import timezone
from datetime import timedelta
from .models import Project, TimeLog
from .forms import ProjectForm, TimeLogForm


class ProjectListView(LoginRequiredMixin, ListView):
    model = Project
    template_name = 'projects/project_list.html'
    context_object_name = 'projects'
    ordering = ['deadline']

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['now'] = timezone.now().date()
        return context


class ProjectDetailView(LoginRequiredMixin, DetailView):
    model = Project
    template_name = 'projects/project_detail.html'
    context_object_name = 'project'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        project = self.object

        # Phases
        context['phases'] = project.phases.all()
        context['phase_form'] = ProjectPhaseForm()

        # Materials
        context['materials'] = project.materials.all()

        # Logs
        context['logs'] = project.timelog_set.order_by('-date')[:5]

        # Total Hours
        context['total_hours'] = project.total_hours

        # Chart Data: Hours This Week (Mon-Sun)
        today = timezone.now().date()
        start_of_week = today - timedelta(days=today.weekday())  # Monday
        end_of_week = start_of_week + timedelta(days=6)         # Sunday

        weekly_logs = project.timelog_set.filter(
            date__range=[start_of_week, end_of_week]
        )
        # Aggregating by day
        daily_hours = {}
        for log in weekly_logs:
            daily_hours[log.date] = (
                daily_hours.get(log.date, 0) + float(log.hours)
            )

        chart_labels = []
        chart_data = []

        current_day = start_of_week
        while current_day <= end_of_week:
            chart_labels.append(current_day.strftime('%a'))  # Mon, Tue...
            chart_data.append(daily_hours.get(current_day, 0))
            current_day += timedelta(days=1)

        context['chart_labels'] = chart_labels
        context['chart_data'] = chart_data

        return context


class ProjectCreateView(LoginRequiredMixin, CreateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'
    success_url = reverse_lazy('projects:project_list')


class ProjectUpdateView(LoginRequiredMixin, UpdateView):
    model = Project
    form_class = ProjectForm
    template_name = 'projects/project_form.html'


class ProjectDeleteView(LoginRequiredMixin, DeleteView):
    model = Project
    template_name = 'projects/project_confirm_delete.html'
    success_url = reverse_lazy('projects:project_list')


class TimeLogListView(LoginRequiredMixin, ListView):
    model = TimeLog
    template_name = 'projects/timelog_list.html'
    context_object_name = 'timelogs'
    ordering = ['-date']


class TimeLogCreateView(LoginRequiredMixin, CreateView):
    model = TimeLog
    form_class = TimeLogForm
    template_name = 'projects/timelog_form.html'
    success_url = reverse_lazy('projects:timelog_list')

class TimeLogUpdateView(LoginRequiredMixin, UpdateView):
    model = TimeLog
    form_class = TimeLogForm
    template_name = 'projects/timelog_form.html'
    success_url = reverse_lazy('projects:timelog_list')

from .models import Material
from .forms import MaterialForm
import os

class MaterialListView(LoginRequiredMixin, ListView):
    model = Material
    template_name = 'projects/material_list.html'
    context_object_name = 'materials'
    ordering = ['-id']

class MaterialCreateView(LoginRequiredMixin, CreateView):
    model = Material
    form_class = MaterialForm
    template_name = 'projects/material_form.html'
    success_url = reverse_lazy('projects:material_list')

    def form_valid(self, form):
        material = form.save(commit=False)
        
        # Auto-detect icon
        icon = 'fa-file'
        if material.file:
            ext = os.path.splitext(material.file.name)[1].lower()
            if ext in ['.pdf']:
                icon = 'fa-file-pdf'
            elif ext in ['.doc', '.docx']:
                icon = 'fa-file-word'
            elif ext in ['.xls', '.xlsx', '.csv']:
                icon = 'fa-file-excel'
            elif ext in ['.ppt', '.pptx']:
                icon = 'fa-file-powerpoint'
            elif ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp']:
                icon = 'fa-file-image'
            elif ext in ['.zip', '.rar', '.7z', '.tar', '.gz']:
                icon = 'fa-file-archive'
            elif ext in ['.py', '.html', '.css', '.js', '.json', '.xml']:
                icon = 'fa-file-code'
            elif ext in ['.txt', '.md']:
                icon = 'fa-file-alt'
        elif material.url:
            icon = 'fa-link'
            
        material.icon_class = icon
        return super().form_valid(form)

class MaterialUpdateView(LoginRequiredMixin, UpdateView):
    model = Material
    form_class = MaterialForm
    template_name = 'projects/material_form.html'
    success_url = reverse_lazy('projects:material_list')
    
    def form_valid(self, form):
        material = form.save(commit=False)
        # Auto-detect icon logic again
        icon = 'fa-file'
        if material.file:
            ext = os.path.splitext(material.file.name)[1].lower()
            if ext in ['.pdf']: icon = 'fa-file-pdf'
            elif ext in ['.doc', '.docx']: icon = 'fa-file-word'
            elif ext in ['.xls', '.xlsx', '.csv']: icon = 'fa-file-excel'
            elif ext in ['.ppt', '.pptx']: icon = 'fa-file-powerpoint'
            elif ext in ['.jpg', '.jpeg', '.png', '.gif', '.webp']: icon = 'fa-file-image'
            elif ext in ['.zip', '.rar', '.7z', '.tar', '.gz']: icon = 'fa-file-archive'
            elif ext in ['.py', '.html', '.css', '.js', '.json', '.xml']: icon = 'fa-file-code'
            elif ext in ['.txt', '.md']: icon = 'fa-file-alt'
        elif material.url:
            icon = 'fa-link'
            
        material.icon_class = icon
        return super().form_valid(form)

class MaterialDeleteView(LoginRequiredMixin, DeleteView):
    model = Material
    template_name = 'projects/material_confirm_delete.html'
    success_url = reverse_lazy('projects:material_list')

from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from .models import ProjectPhase
from .forms import ProjectPhaseForm

@login_required
@require_POST
def project_phase_create(request, slug):
    project = get_object_or_404(Project, slug=slug)
    form = ProjectPhaseForm(request.POST)
    if form.is_valid():
        phase = form.save(commit=False)
        phase.project = project
        # Set order to be last
        last_phase = project.phases.order_by('-order').first()
        if last_phase:
            phase.order = last_phase.order + 1
        phase.save()
    return redirect('projects:project_detail', slug=slug)

@login_required
@require_POST
def project_phase_toggle(request, pk):
    phase = get_object_or_404(ProjectPhase, pk=pk)
    phase.is_completed = not phase.is_completed
    phase.save()
    return redirect('projects:project_detail', slug=phase.project.slug)

@login_required
@require_POST
def project_phase_delete(request, pk):
    phase = get_object_or_404(ProjectPhase, pk=pk)
    project_slug = phase.project.slug
    phase.delete()
    return redirect('projects:project_detail', slug=project_slug)

from django.db.models import Q
from django.views.generic import TemplateView

class SearchResultsView(LoginRequiredMixin, TemplateView):
    template_name = 'projects/search_results.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        query = self.request.GET.get('q')
        
        if query:
            context['query'] = query
            context['projects'] = Project.objects.filter(
                Q(title__icontains=query) | 
                Q(client__icontains=query) |
                Q(description__icontains=query)
            ).distinct()
            
            context['timelogs'] = TimeLog.objects.filter(
                Q(description__icontains=query) |
                Q(project__title__icontains=query)
            ).distinct()
            
            context['materials'] = Material.objects.filter(
                Q(name__icontains=query) |
                Q(project__title__icontains=query)
            ).distinct()
            
        return context
