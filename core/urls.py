from django.urls import path
from .views import DashboardView, ProfileView, ProMemberView

app_name = 'core'

urlpatterns = [
    path('', DashboardView.as_view(), name='dashboard'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('pro/', ProMemberView.as_view(), name='pro_member'),
]
