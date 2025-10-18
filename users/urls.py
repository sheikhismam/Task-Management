from django.urls import path
from users.views import *
from core.views import home
urlpatterns = [
    path('register/', register, name='register'),
    path('log-in/', log_in, name="log-in"),
    path('', home, name="home"),
    path('log-out/', log_out, name='log-out'),
    path('activate/<int:user_id>/<str:token>/', activate_user, name='activate-user'),
    path('admin/dashboard/', admin_dashboard, name='admin-dashboard'),
    path('admin/<int:user_id>/assign-role/', assign_role, name="assign-role"),
    path('admin/create-group/', create_group, name='create-group'),
    path('admin/group-list/', show_group_list, name='group-list')
]
