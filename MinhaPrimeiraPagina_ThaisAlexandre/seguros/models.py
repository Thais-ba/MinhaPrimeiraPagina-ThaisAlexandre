from django.db import models

# Create your models here.

from django.db import models

# Cliente
class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField()
    
    def __str__(self):
        return self.nome

# Tipo de Seguro: Auto, Vida, Residencial
class Seguro(models.Model):
    tipo = models.CharField(max_length=50) 
    valor = models.DecimalField(max_digits=10, decimal_places=2)
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    
    def __str__(self):
        return f"{self.tipo} - {self.cliente.nome}"

# Sinistro
class Sinistro(models.Model):
    descricao = models.TextField()
    data = models.DateField()
    seguro = models.ForeignKey(Seguro, on_delete=models.CASCADE)

    def __str__(self):
        return f"Sinistro em {self.data}"