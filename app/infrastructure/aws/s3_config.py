from dotenv import load_dotenv
import os

load_dotenv()

AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY")
AWS_DEFAULT_REGION = os.environ.get("AWS_DEFAULT_REGION")
S3_SOURCE_BUCKET = os.environ.get("S3_SOURCE_BUCKET")
S3_DEST_BUCKET = os.environ.get("S3_DEST_BUCKET")
S3_SOURCE_PREFIX = os.environ.get("S3_SOURCE_PREFIX")
S3_DEST_PREFIX = os.environ.get("S3_DEST_PREFIX")
