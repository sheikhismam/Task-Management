from django.urls import path
from users.views import *
from core.views import home
urlpatterns = [
    path('register/', register, name='register'),
    path('log-in/', log_in, name="log-in"),
    path('', home, name="home"),
    path('log-out/', log_out, name='log-out')
]
