
from django.urls import path
from . import views

app_name="app"

urlpatterns = [
   
    path("login/",views.Loginpage, name="login"),
    path("result/",views.resultpage, name="result"),
]