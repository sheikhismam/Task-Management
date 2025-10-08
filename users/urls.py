from django.urls import path
from users.views import *
urlpatterns = [
    path('sign-up', sign_up, name='sign-up'),
]
