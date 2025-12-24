from django.urls import path
from instamart.views import *

app_name="anything"

urlpatterns = [
    path('insta/',insta,name="insta"),
    path('message/',message,name='message'),
]
