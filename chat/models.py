from django.db import models

# Create your models here.
class Mensagem(models.Model):
    sala = models.CharField(max_length=255)
    usuario = models.CharField(max_length=50, default="Anônimo") # <-- Novo campo
    conteudo = models.TextField()
    data_envio = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['data_envio']

    def __str__(self):
        return f"[{self.sala}] {self.usuario}: {self.conteudo[:20]}"