from django.urls import path
from .views import SeriesListView, SeriesDetailView, SeriesCreateView, SeriesUpdateView, SeriesDeleteView

urlpatterns = [
    path('', SeriesListView.as_view(), name='series-list'),
    path('serie/<int:pk>/', SeriesDetailView.as_view(), name='series-detail'),
    path('nova/', SeriesCreateView.as_view(), name='series-create'),
    path('editar/<int:pk>/', SeriesUpdateView.as_view(), name='series-update'),
    path('excluir/<int:pk>/', SeriesDeleteView.as_view(), name='series-delete'),
]
