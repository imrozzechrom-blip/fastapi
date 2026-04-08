from django.urls import path
from . import views
urlpatterns = [
    path("", views.home_view , name="home"),
    path("user", views.user_api , name="user"),
    path("login", views.jwt_login , name="login"),
    path("todo", views.todo_api , name="todo"),
    path("todo/<int:todo_id>", views.todo_detail_api , name="todo"),
]

