
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .models import Series

class SeriesListView(ListView):
	model = Series
	template_name = 'listar.html'

class SeriesDetailView(DetailView):
	model = Series
	template_name = 'detalhe.html'

class SeriesCreateView(CreateView):
	model = Series
	fields = ['nome', 'genero', 'temporadas', 'ano_lancamento', 'sinopse']
	template_name = 'form.html'
	success_url = reverse_lazy('series-list')

class SeriesUpdateView(UpdateView):
	model = Series
	fields = ['nome', 'genero', 'temporadas', 'ano_lancamento', 'sinopse']
	template_name = 'form.html'
	success_url = reverse_lazy('series-list')

class SeriesDeleteView(DeleteView):
	model = Series
	template_name = 'confirm_delete.html'
	success_url = reverse_lazy('series-list')
