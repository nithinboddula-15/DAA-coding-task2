import itertools
def generate_otps():
    """Generate all possible 4-digit OTP combinations."""
    digits = '0123456789'
    otps = [''.join(p) for p in itertools.product(digits, repeat=4)]
    return otps

def brute_force_otp(target_otp):
    """Attempt to brute-force the OTP."""
    otps = generate_otps()
    for otp in otps:
        print(f"Trying OTP: {otp}")
        if otp == target_otp:
            print(f"OTP {otp} cracked successfully!")
            return otp
    print("Failed to crack the OTP.")
    return None

if __name__ == "__main__":
    target_otp = input("Enter the 4-digit OTP to crack: ")
    if len(target_otp) != 4 or not target_otp.isdigit():
        print("Invalid OTP format. Please enter a 4-digit number.")
    else:
        brute_force_otp(target_otp)