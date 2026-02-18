from django.views.generic import TemplateView, UpdateView
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from django.utils import timezone
from datetime import timedelta
from projects.models import Project


class DashboardView(LoginRequiredMixin, TemplateView):
    template_name = 'core/dashboard.html'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)

        # Featured Project (e.g., the one with the closest deadline)
        featured_project = Project.objects.filter(
            status='active'
        ).order_by('deadline').first()

        context['featured_project'] = featured_project

        if featured_project:
            # Add context for the featured project (same logic as detail view)
            context['phases'] = featured_project.phases.all()
            context['materials'] = featured_project.materials.all()
            context['total_hours'] = featured_project.total_hours

            # Chart Data for Dashboard
            today = timezone.now().date()
            start_of_week = today - timedelta(days=today.weekday())
            end_of_week = start_of_week + timedelta(days=6)

            weekly_logs = featured_project.timelog_set.filter(
                date__range=[start_of_week, end_of_week]
            )
            daily_hours = {}
            for log in weekly_logs:
                daily_hours[log.date] = (
                    daily_hours.get(log.date, 0) + float(log.hours)
                )

            chart_labels = []
            chart_data = []
            current_day = start_of_week
            while current_day <= end_of_week:
                chart_labels.append(current_day.strftime('%a'))
                chart_data.append(daily_hours.get(current_day, 0))
                current_day += timedelta(days=1)

            context['chart_labels'] = chart_labels
            context['chart_data'] = chart_data

        # Upcoming Deadlines (excluding the featured one if desired, or all)
        context['upcoming_deadlines'] = Project.objects.filter(
            status='active'
        ).order_by('deadline')[:3]

        return context


class ProfileView(LoginRequiredMixin, UpdateView):
    model = User
    fields = ['first_name', 'last_name', 'email']
    template_name = 'core/profile.html'
    success_url = reverse_lazy('core:profile')

    def get_object(self):
        return self.request.user

    def form_valid(self, form):
        from django.contrib import messages
        messages.success(self.request, 'Profile updated successfully!')
        return super().form_valid(form)


class ProMemberView(TemplateView):
    template_name = 'core/pro.html'
