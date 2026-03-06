import mercadopago
from django.conf import settings
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("MP_ACCESS_TOKEN")

# No futuro, coloca o teu Access Token no .env
# Podes obter um de teste em: https://www.mercadopago.com.br
sdk = mercadopago.SDK("TEU_ACCESS_TOKEN_AQUI")

def criar_preferencia_pagamento(flash_obj):
    """
    Cria uma preferência de checkout que aceita:
    - Cartão de Crédito (diversas bandeiras com parcelamento)
    - PIX
    - Cartão de Débito
    """
    
    preference_data = {
        "items": [
            {
                "id": str(flash_obj.id),
                "title": f"Tattoo Flash: {flash_obj.titulo}",
                "description": flash_obj.storytelling,
                "quantity": 1,
                "unit_price": float(flash_obj.preco_base),
                "currency_id": "BRL"
            }
        ],
        "payment_methods": {
            "excluded_payment_types": [
                {"id": "ticket"} # Excluímos boleto se quiseres apenas pagamentos rápidos
            ],
            "installments": 12 # Permite parcelamento até 12x
        },
        # URLs para onde o cliente volta após pagar
        "back_urls": {
            "success": "http://teusite.com",
            "failure": "http://teusite.com",
            "pending": "http://teusite.com"
        },
        "auto_return": "approved",
        # Identificador para sabermos qual flash foi vendido no Webhook
        "external_reference": str(flash_obj.id)
    }

    preference_response = sdk.preference().create(preference_data)
    return preference_response["response"]
BASE_URL = "https://punctiliously-nonsaleable-cordell.ngrok-free.dev"

def criar_preferencia_pagamento(flash_obj):
    preference_data = {
        # ... outros campos
        "notification_url": f"{BASE_URL}/webhooks/mercado-pago",
        "back_urls": {
            "success": f"{BASE_URL}/sucesso",
            "failure": f"{BASE_URL}/erro",
        }
    }