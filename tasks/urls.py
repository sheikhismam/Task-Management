from django.urls import path
from tasks.views import manager_dashboard, user_dashboard, test

urlpatterns = [
    path('user-dashboard/', user_dashboard),
    path('test/', test),
    path('manager-dashboard/', manager_dashboard)
]
