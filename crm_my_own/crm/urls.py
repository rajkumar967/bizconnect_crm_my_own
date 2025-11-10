from django.urls import path
from . import views

appname = 'crm'

urlpatterns = [
    path('',views.index, name = 'index'),
]
