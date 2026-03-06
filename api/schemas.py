from pydantic import BaseModel, Field
from typing import Optional

class FlashBase(BaseModel):
    titulo: str
    storytelling: str = Field(..., max_length=50)
    preco_base: float
    tipo_cor: str

class FlashRead(FlashBase):
    """Esta é a classe que o main.py está a procurar"""
    id: int
    imagem_url: str
    vendido: bool
    parcelas_12x: float
    valor_total_exibicao: str

    class Config:
        from_attributes = True

class FlashUpdate(BaseModel):
    vendido: bool

class FlashRead(FlashBase):
    id: int
    imagem_url: str
    vendido: bool
    parcelas_12x: float
    valor_total_exibicao: str
    checkout_url: Optional[str] = None

