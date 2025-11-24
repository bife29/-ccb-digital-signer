from app.application.commands.sign_ccb_command import SignCcbCommand
from app.application.usecases.sign_ccb_usecase import SignCcbUseCase
from app.infrastructure.pdf.pdf_handler import PdfHandler
from app.infrastructure.signer.signer import Signer
from app.infrastructure.s3.s3_handler import S3Handler

def assinar_ccb_lote_handler(s3_paths, token):
    pdf_handler = PdfHandler()
    signer = Signer()
    s3_handler = S3Handler()
    usecase = SignCcbUseCase(pdf_handler, signer, s3_handler)
    commands = [SignCcbCommand(path, token) for path in s3_paths]
    return usecase.execute_batch(commands)
