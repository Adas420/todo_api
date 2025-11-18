from django.urls import path
from . import views

urlpatterns = [
    path('tasks/', views.tasks_view, name='tasks-list-create'),
    path('tasks/<int:id>/done/', views.task_done, name='task-done'),
    path('tasks/<int:id>/', views.task_delete, name='task-delete'),
]
