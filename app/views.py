from django.shortcuts import render
from django.urls import reverse_lazy
# Create your views here.
from app.models import *
from django.views.generic import ListView,DetailView,TemplateView,CreateView,UpdateView,DeleteView

class school_list(ListView):
    model=School
    context_object_name='schools'
    ordering=['scname']

class school_detail(DetailView):
    model=School
    context_object_name='RSO'
class Home(TemplateView):
    template_name='app/Home.html'

class SchoolCreate(CreateView):
    model=School
    fields='__all__'

class SchoolUpdate(UpdateView):
    model=School
    fields='__all__'

class SchoolDelete(DeleteView):
    model=School
    context_object_name='SCO'
    success_url=reverse_lazy('school_list')
