from django.urls import path
from tasks.views import *

urlpatterns = [
    path('user-dashboard/', employee_dashboard, name='user-dashboard'),
    path('manager-dashboard/', manager_dashboard, name="manager-dashboard"),
    path('create-task/', CreateTask.as_view(), name="create-task"),
    path('view-task/', ViewProject.as_view(), name='view-task'),
    path('update-task/<int:task_id>/', UpdateTask.as_view(), name='update-task'),
    path('delete-task/<int:id>/', delete_task, name='delete-task'),
    path('task/<int:task_id>/details/', ViewTaskDetail.as_view(), name='task-details'),
    path('dashboard/', dashboard, name="dashboard"),
    path('greetings/', PeaceGreetings.as_view(greetings="How are you doing?"), name="greetings")
]
