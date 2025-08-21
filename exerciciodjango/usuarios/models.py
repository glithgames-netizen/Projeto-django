from django.db import models

class Cliente(models.Model):
    nome = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    endereco = models.CharField(max_length=100)
    telefone = models.CharField(max_length=15)  
class Produto(models.Model):
    nome = models.CharField(max_length=100)
    descricao = models.TextField()
    preco = models.DecimalField(max_digits= 6, decimal_places=2) 
    disponivel = models.BooleanField()
class Carrinho(models.Model):
    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    produtos = models.ManyToManyField(Produto)
    criado_em = models.DateTimeField(auto_now_add=True)
    finalizado = models.BooleanField() 

from .models import Cliente, Carrinho  # importa os modelos já criados
class Pedido(models.Model):
    STATUS_CHOICES = [  # tupla de opções para o campo 'status'
        ('pendente', 'Pendente'),
        ('preparo', 'Em Preparo'),
        ('entregue', 'Entregue'),
        ('cancelado', 'Cancelado'),
    ]

    cliente = models.ForeignKey(Cliente, on_delete=models.CASCADE)
    # Cada pedido está vinculado a UM cliente.
    # Se o cliente for deletado, todos os pedidos dele também serão apagados.

    carrinho = models.ForeignKey(Carrinho, on_delete=models.CASCADE)
    # Cada pedido corresponde a UM carrinho.
    # Isso garante que o conteúdo do pedido venha de um carrinho previamente criado.

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pendente')
    # Esse campo só aceita os valores definidos em STATUS_CHOICES.
    # 'max_length=20' é suficiente para qualquer uma das opções.

    total = models.DecimalField(max_digits=8, decimal_places=2)
    # Valor total do pedido. Exemplo: 1999.99 (até 6 dígitos antes da vírgula e 2 depois)

    data_pedido = models.DateTimeField(auto_now_add=True)
    # Armazena a data/hora exata em que o pedido foi criado.
    # auto_now_add=True significa que o valor é preenchido automaticamente ao salvar.

    def __str__(self):
        return f"Pedido #{self.pk} - Cliente: {self.cliente.nome}"
  