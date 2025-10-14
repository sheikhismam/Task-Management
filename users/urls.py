from django.urls import path
from users.views import *
urlpatterns = [
    path('sign-up/', sign_up, name='sign-up'),
    path('user-created/', user_created, name='user-created'),
    path('sign-in/', sign_in, name="sign-in"),
    path('log-out/', sign_out, name="log-out")
]
