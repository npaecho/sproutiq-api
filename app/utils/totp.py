import pyotp

def generate_totp_secret():
    return pyotp.random_base32()

def get_totp_uri(email: str, secret: str):
    return pyotp.totp.TOTP(secret).provisioning_uri(
        name=email,
        issuer_name="MyAuthAPI"
    )

def verify_totp(secret: str, code: str):
    totp = pyotp.TOTP(secret)
    return totp.verify(code)