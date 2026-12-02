
from django.urls import path
from . import views

urlpatterns = [
    path("", views.pic_list, name="pic_list"),
    path("create/", views.pic_create, name="pic_create"),
    path("<int:pk>/edit/", views.pic_edit, name="pic_edit"),
    path("<int:pk>/delete/", views.pic_delete, name="pic_delete"),
    path("register/", views.register, name="register"),
]