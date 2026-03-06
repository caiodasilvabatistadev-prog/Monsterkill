from fastapi import HTTPException
from shop.models import Flash
import mercadopago



def get_flash_by_id(flash_id: int):
    
    flash = Flash.objects.filter(id=flash_id).first()
    if not flash:
        raise HTTPException(
            status_code=404, 
            detail=f"Flash com ID {flash_id} não encontrado"
        )
    return flash

def get_formatar_flash(flash_id: int):
    """Busca o flash e retorna um dicionário formatado para a API."""
    f = get_flash_by_id(flash_id)
    
    preco = float(f.preco_base)
    return {
        "id": f.id,
        "titulo": f.titulo,
        "storytelling": f.storytelling,
        "tipo_cor": f.tipo_cor,
        "preco_base": preco,
        "imagem_url": f.imagem.url if f.imagem else "",
        "vendido": f.vendido,
        "parcelas_12x": round(preco / 12, 2),
        "valor_total_exibicao": f"R$ {preco:.2f}"
    }

def atualizar_status_venda(flash_id: int, vendido: bool):
    """Atualiza o status de venda de um Flash no banco de dados."""
    flash = get_flash_by_id(flash_id)
    
    flash.vendido = vendido
    flash.save() # 💾 Salva a alteração no banco de dados do Django
    
    # Retornamos o objeto formatado para bater com o Schema da rota
    return get_formatar_flash(flash_id)

def deletar_flash(flash_id: int):
    """Remove um flash do catálogo e retorna os dados do que foi removido."""
    flash_para_deletar = get_flash_by_id(flash_id)
    dados_retorno = get_formatar_flash(flash_id)
    
    flash_para_deletar.delete() # 🗑️ Remove do banco
    return dados_retorno

def processar_notificacao(payment_id: str):
    """Consulta o status no Mercado Pago e atualiza o banco."""
    # Substitua pelo seu token real ou variável de ambiente
    sdk = mercadopago.SDK("YOUR_ACCESS_TOKEN") 
    payment_info = sdk.payment().get(payment_id)
    resposta = payment_info.get("response")

    if resposta and resposta.get("status") == "approved":
        external_ref = resposta.get("external_reference")
        if external_ref:
            flash_id = int(external_ref)
            return atualizar_status_venda(flash_id, vendido=True)
    
    return None