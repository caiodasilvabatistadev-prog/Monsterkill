from django.contrib import admin

# Register your models here.
from django.contrib import admin
from django.utils.html import format_html
from .models import Flash

@admin.register(Flash)
class FlashAdmin(admin.ModelAdmin):
    # Adicionamos 'exibir_miniatura' na lista
    list_display = ('exibir_miniatura', 'titulo', 'preco_base', 'vendido')
    list_filter = ('vendido', 'tipo_cor')
    
    # Função para gerar a miniatura no Admin
    def exibir_miniatura(self, obj):
        if obj.imagem:
            return format_html('<img src="{}" style="width: 50px; height:50px; border-radius: 5px;" />', obj.imagem.url)
        return "Sem imagem"
    
    exibir_miniatura.short_description = 'Miniatura'
