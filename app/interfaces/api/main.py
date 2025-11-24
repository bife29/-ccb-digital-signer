from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
from app.interfaces.api.handlers import assinar_ccb_lote_handler
from fastapi.responses import JSONResponse
from app.interfaces.api.routes.electronic_signature import router as electronic_signature_router
from app.infra.cross_cutting.log_settings import startup_logger

app = FastAPI(title="CCB Digital Signer API")
app.include_router(electronic_signature_router, prefix="/api")
startup_logger("ccb-digital-signer")

class AssinarCcbLoteRequest(BaseModel):
    s3_paths: List[str]
    token: str  # Token de acesso temporário para assinatura

class AssinarCcbLoteResponse(BaseModel):
    arquivos: List[dict]  # [{"s3_path": str, "status": str, "mensagem": str}]

@app.post("/assinar-ccb-lote")
def assinar_ccb_lote(request: AssinarCcbLoteRequest):
    resultado = assinar_ccb_lote_handler(request.s3_paths, request.token)
    return JSONResponse(content=resultado)
