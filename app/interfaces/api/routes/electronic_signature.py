from fastapi import APIRouter, HTTPException
from app.application.commands.sign_document_hash import SignDocumentHashCommand
from app.application.queries.verify_document_hash import VerifyDocumentHashQuery
from app.domain.value_objects.hash_signature import HashSignature
from app.infrastructure.crypto.hash_utils import generate_sha256
from app.infrastructure.aws.kms_signature_client import KmsSignatureClient
from app.infrastructure.storage.metadata_repository import MetadataRepository

router = APIRouter()

@router.post("/assinar-eletronico")
def assinar_eletronico(document_id: str, pdf_bytes: bytes, signed_by: str):
    hash_value = generate_sha256(pdf_bytes)
    kms_client = KmsSignatureClient()
    signature = kms_client.sign(hash_value)
    hash_sig = HashSignature(document_id, hash_value, "endosso_ccb", signed_by, signature)
    repo = MetadataRepository()
    repo.store_metadata(document_id, hash_sig.to_dict())
    return hash_sig.to_dict()

@router.post("/verificar-assinatura")
def verificar_assinatura(document_id: str, pdf_bytes: bytes):
    hash_value = generate_sha256(pdf_bytes)
    repo = MetadataRepository()
    metadata = repo.get_metadata(document_id)
    if not metadata:
        raise HTTPException(status_code=404, detail="Metadados não encontrados")
    kms_client = KmsSignatureClient()
    valid = kms_client.verify(hash_value, metadata.get("signature"))
    return {"document_id": document_id, "valid": valid}
