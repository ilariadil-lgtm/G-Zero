from django.urls import path
from .views import (
    ProjectListView, ProjectDetailView, ProjectCreateView,
    ProjectUpdateView, ProjectDeleteView, TimeLogListView, TimeLogCreateView,
    TimeLogUpdateView, MaterialListView, MaterialCreateView, MaterialUpdateView, MaterialDeleteView
)
from . import views

app_name = 'projects'

urlpatterns = [
    path('', ProjectListView.as_view(), name='project_list'),
    path('add/', ProjectCreateView.as_view(), name='project_create'),
    path('timelogs/all/', TimeLogListView.as_view(), name='timelog_list'),
    path('timelogs/add/', TimeLogCreateView.as_view(), name='timelog_create'),
    path('timelogs/<int:pk>/update/', TimeLogUpdateView.as_view(), name='timelog_update'),
    path('materials/', MaterialListView.as_view(), name='material_list'),
    path('materials/add/', MaterialCreateView.as_view(), name='material_create'),
    path('materials/<int:pk>/update/', MaterialUpdateView.as_view(), name='material_update'),
    path('materials/<int:pk>/delete/', MaterialDeleteView.as_view(), name='material_delete'),
    path('search/', views.SearchResultsView.as_view(), name='search_results'),
    path('phases/<slug:slug>/add/', views.project_phase_create, name='phase_create'),
    path('phases/<int:pk>/toggle/', views.project_phase_toggle, name='phase_toggle'),
    path('phases/<int:pk>/delete/', views.project_phase_delete, name='phase_delete'),
    # Generic slug paths must be last
    path('<slug:slug>/', ProjectDetailView.as_view(), name='project_detail'),
    path('<slug:slug>/update/', ProjectUpdateView.as_view(), name='project_update'),
    path('<slug:slug>/delete/', ProjectDeleteView.as_view(), name='project_delete'),
]
