import os
import django
import json
from fastapi import Request, FastAPI, status, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.middleware.wsgi import WSGIMiddleware
from django.core.wsgi import get_wsgi_application
from typing import List

# 1. Configuração do ambiente Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')
django.setup()

# 2. Imports do projeto (devem vir após o django.setup)
from . import schemas
from . import services
from . import payment

app = FastAPI(
    title="Monsterkill Tattoo API",
    description="E-commerce de Flash Tattoos",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- ROTAS DE LEITURA ---

@app.get("/", tags=["Home"])
def home():
    return {
        "projeto": "Monsterkill Tattoo E-commerce",
        "status": "Online",
        "docs": "/docs"
    }

@app.get("/flashes", response_model=List[schemas.FlashRead], tags=["Vitrine"])
def listar_todos_os_flashes():
    return services.get_flashes_disponiveis()

@app.get("/flashes/{flash_id}", response_model=schemas.FlashRead, tags=["Vitrine"])
def detalhar_flash(flash_id: int):
    return services.get_formatar_flash(flash_id)

# --- ROTAS DE OPERAÇÃO ---

@app.patch("/flashes/{flash_id}/venda", response_model=schemas.FlashRead, tags=["Operacional"])
def confirmar_venda_flash(flash_id: int, dados: schemas.FlashUpdate):
    return services.atualizar_status_venda(flash_id, dados.vendido)

@app.delete("/flashes/{flash_id}", status_code=status.HTTP_204_NO_CONTENT, tags=["Operacional"])
def remover_flash_do_catalogo(flash_id: int):
    services.deletar_flash(flash_id)
    return None

@app.post("/flashes/{flash_id}/comprar", tags=["Pagamento"])
def gerar_checkout_flash(flash_id: int):
    flash = services.get_flash_by_id(flash_id)
    if flash.vendido:
        raise HTTPException(status_code=400, detail="Este flash já foi vendido")
    res = payment.criar_preferencia_pagamento(flash)
    return {"checkout_url": res["init_point"]}

# --- WEBHOOK (MERCADO PAGO) ---
@app.post("/webhooks/mercado-pago")
async def receber_notificacao_pagamento(request: Request):
    try:
        # Tudo aqui dentro tem que estar alinhado (ex: 8 espaços)
        dados = await request.json()
        # ... sua lógica ...
        return {"status": "sucesso"}
    except Exception as e:
        # Este bloco precisa existir para o 'try' funcionar
        return {"status": "erro", "detalhe": str(e)}