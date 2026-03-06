from django.db import models

 


class Flash(models.Model):
    titulo = models.CharField(max_length=100)
    storytelling = models.CharField(max_length=50)
    preco_base = models.DecimalField(max_digits=10, decimal_places=2)
    imagem = models.ImageField(upload_to='flashes/')
    tipo_cor = models.CharField(
        max_length=20, 
        choices=[('PRETO', 'Preto'), ('COLORIDO', 'Colorido')], 
        default='PRETO'
    )
    vendido = models.BooleanField(default=False)

    def __str__(self):
        return self.titulo
