from django.db import models
from django.contrib.auth.models import User

# Create your models here.

class Casal(models.Model):
    
    #Usuário responsável por criar o casal
    usuario1 = models.OneToOneField(
        User,
        on_delete = models.CASCADE, #Em caso de remoção tudo é eliminado, efeito casacata
        related_name = 'criar_casal' 
    )

    #Segundo usuário do casal
    usuario2 = models.OneToOneField(
        User,
        on_delete = models.SET_NULL, #Quando delete é configurado para Null
        related_name = 'companheiro_casal' ,
        null = True,
        blank = True #Assim podemos ter o usuário com valor null no Banco de Dados e blank no Formulário Django
    )

    codigo_convite = models.CharField(max_length=8, unique= True)
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Casal {self.id_casal}: {self.usuario1} e {self.usuario2}"
    