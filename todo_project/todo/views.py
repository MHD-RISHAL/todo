from django.views.generic import TemplateView, ListView, CreateView, DeleteView
from django.urls import reverse_lazy
from .models import Todo

class HomeView(TemplateView):
    template_name = 'index.html'

class TodoListView(ListView):
    model = Todo
    template_name = 'todo_list.html'
    context_object_name = 'todos'

class TodoCreateView(CreateView):
    model = Todo
    fields = ['title', 'description']
    template_name = 'todo_form.html'
    success_url = reverse_lazy('home')

class TodoDeleteView(DeleteView):
    model = Todo
    template_name = 'todo_confirm_delete.html'
    success_url = reverse_lazy('todo_list')