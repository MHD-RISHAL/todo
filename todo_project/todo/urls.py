from django.urls import path
from .views import HomeView, TodoListView, TodoCreateView, TodoDeleteView

urlpatterns = [
    path('', HomeView.as_view(), name='home'),
    path('list/', TodoListView.as_view(), name='todo_list'),
    path('create/', TodoCreateView.as_view(), name='todo_create'),
    path('delete/<int:pk>/', TodoDeleteView.as_view(), name='todo_delete'),
]