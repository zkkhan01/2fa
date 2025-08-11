import pyotp
import qrcode
import sys

def generate_qr_code(secret, username='username', issuer_name='Zain Khan'):

    uri = pyotp.totp.TOTP(secret).provisioning_uri(name=username, issuer_name=issuer_name)

# Generate QR code and save as png
    qr = qrcode.make(uri)
    qr_file = 'qr_2fa.png'
    qr.save(qr_file)
    print(f"QR code saved to {qr_file}. Scan it with your authenticator app.")
    print(f"If you can't scan, manually enter this secret key: {secret}")

def main():
    secret = pyotp.random_base32()
    totp = pyotp.TOTP(secret)
    print("Your new secret key is:", secret)
    
    generate_qr_code(secret)
    
    print("Current OTP:", totp.now())
    
    while True:
        user_otp = input("Enter OTP from your authenticator app to verify: ").strip()
        if totp.verify(user_otp):
            print("OTP is valid! Two-factor authentication setup complete.")
            break
        else:
            print("Invalid OTP. Please try again.")

if __name__ == '__main__':
    try:
        import pyotp
        import qrcode
    except ImportError:
        print("Please install dependencies with: pip install pyotp qrcode[pil]")
        sys.exit(1)
    main()
