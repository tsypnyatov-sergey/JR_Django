
from django.urls import path

from .views import my_first_view, counter

app_name = 'apps.blog'

urlpatterns = [
    path('my_first_view/', my_first_view),
    path('counter/<num>/', counter)
]
