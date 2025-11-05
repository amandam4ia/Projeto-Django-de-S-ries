
from django.db import models

class Series(models.Model):
	nome = models.CharField(max_length=100)
	genero = models.CharField(max_length=50)
	temporadas = models.PositiveIntegerField()
	ano_lancamento = models.PositiveIntegerField()
	sinopse = models.TextField()

	def __str__(self):
		return self.nome
