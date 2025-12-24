from django.urls import path
from food.views import *
app_name="something"

urlpatterns = [
    path('foo/',foo,name='foo'),
    path('message/',message,name='message'),
]
