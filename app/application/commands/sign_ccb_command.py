class SignCcbCommand:
    def __init__(self, s3_path: str, token: str):
        self.s3_path = s3_path
        self.token = token
