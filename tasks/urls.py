from django.urls import path
from tasks.views import *

urlpatterns = [
    path('user-dashboard/', EmployeeDashboardView.as_view(), name='user-dashboard'),
    path('manager-dashboard/', ManagerDashboardView.as_view(), name="manager-dashboard"),
    path('create-task/', CreateTask.as_view(), name="create-task"),
    path('view-project/', ViewProject.as_view(), name='view-project'),
    path('view-task/', ViewTask.as_view(), name='view-task'),
    path('update-task/<int:task_id>/', UpdateTask.as_view(), name='update-task'),
    path('delete-task/<int:task_id>/', DeleteTaskView.as_view(), name='delete-task'),
    path('task/<int:task_id>/details/', ViewTaskDetail.as_view(), name='task-details'),
    path('dashboard/', dashboard, name="dashboard"),
]
