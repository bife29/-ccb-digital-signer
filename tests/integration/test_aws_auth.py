import os
import boto3
import pytest
from botocore.exceptions import NoCredentialsError, ClientError
from dotenv import load_dotenv

load_dotenv()

def test_aws_credentials_env():
    """Valida se as variáveis de ambiente AWS estão definidas."""
    assert os.environ.get("AWS_ACCESS_KEY_ID"), "AWS_ACCESS_KEY_ID não definida"
    assert os.environ.get("AWS_SECRET_ACCESS_KEY"), "AWS_SECRET_ACCESS_KEY não definida"
    assert os.environ.get("AWS_DEFAULT_REGION"), "AWS_DEFAULT_REGION não definida"

def test_aws_s3_connection():
    """Valida se é possível conectar ao S3 com as credenciais fornecidas."""
    s3 = boto3.client("s3")
    try:
        s3.list_buckets()
    except NoCredentialsError:
        pytest.fail("Credenciais AWS inválidas ou não encontradas.")
    except ClientError as e:
        pytest.fail(f"Erro ao conectar ao S3: {e}")

def test_aws_kms_connection():
    """Valida se é possível conectar ao KMS com as credenciais fornecidas."""
    kms = boto3.client("kms")
    try:
        kms.list_keys(Limit=1)
    except NoCredentialsError:
        pytest.fail("Credenciais AWS inválidas ou não encontradas.")
    except ClientError as e:
        pytest.fail(f"Erro ao conectar ao KMS: {e}")
