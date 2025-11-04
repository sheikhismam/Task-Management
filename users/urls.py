from django.urls import path
from users.views import *
from core.views import home
from django.contrib.auth.views import LogoutView, PasswordChangeView, PasswordChangeDoneView

urlpatterns = [
    path('register/', register, name='register'),
    # path('log-in/', log_in, name="log-in"),
    path('log-in/', CustomLoginView.as_view(), name="log-in"),
    path('log-out/', LogOutView.as_view(), name='log-out'),
    path('activate/<int:user_id>/<str:token>/', activate_user, name='activate-user'),
    path('admin/dashboard/', admin_dashboard, name='admin-dashboard'),
    path('admin/<int:user_id>/assign-role/', AssignRoleView.as_view(), name="assign-role"),
    path('admin/create-group/', CreateGroupView.as_view(), name='create-group'),
    path('admin/group-list/', GroupListView.as_view(), name='group-list'),
    path('profile/', ProfileView.as_view(), name="profile"),
    path('password-change/', ChangePassword.as_view(), name="password_change"),
    path('password-change/done/', PasswordChangeDoneView.as_view(template_name='accounts/password_change_done.html'), name="password_change_done"),
    path('password-reset/', CustomPasswordResetView.as_view(), name='password_reset'),
    path('password-reset/confirm/<uidb64>/<token>/', CustomPasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('edit-profile/', EditProfileView.as_view(), name="edit-profile")
]
