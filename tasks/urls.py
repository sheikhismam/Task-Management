from django.urls import path
from tasks.views import manager_dashboard, employee_dashboard, create_task, view_task, update_task, delete_task, view_task_details, dashboard

urlpatterns = [
    path('user-dashboard/', employee_dashboard, name='user-dashboard'),
    path('manager-dashboard/', manager_dashboard, name="manager-dashboard"),
    path('create-task/', create_task, name="create-task"),
    path('view-task/', view_task),
    path('update-task/<int:id>/', update_task, name='update-task'),
    path('delete-task/<int:id>/', delete_task, name='delete-task'),
    path('task/<int:task_id>/details/', view_task_details, name='task-details'),
    path('dashboard/', dashboard, name="dashboard")
]
