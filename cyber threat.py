import re
from urllib.parse import urlparse

print("=" * 55)
print("       CYBERSECURITY AWARENESS TOOLKIT")
print("=" * 55)


# 1. PHISHING URL CHECKER
def phishing_checker():

    print("\n--- PHISHING URL CHECKER ---")

    url = input("Enter a URL: ").strip()

    if not url:
        print("Please enter a URL.")
        return

    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)
    domain = parsed.hostname or ""

    if not domain:
        print("Invalid URL format.")
        return

    suspicious_words = [
        "login", "verify", "account",
        "secure", "update", "free",
        "bank", "password"
    ]

    warnings = []

    if parsed.scheme != "https":
        warnings.append("Website does not use HTTPS.")

    if "@" in parsed.netloc:
        warnings.append("URL contains an @ symbol.")

    if re.match(r"\d+\.\d+\.\d+\.\d+", domain):
        warnings.append("URL uses an IP address.")

    if any(word in domain.lower() for word in suspicious_words):
        warnings.append("Domain contains suspicious keywords.")

    if len(url) > 100:
        warnings.append("URL is unusually long.")

    print("\nRESULT:")

    if warnings:
        print("CAUTION: This URL has suspicious indicators.")

        for warning in warnings:
            print("⚠", warning)

        print("Do not enter personal information until verified.")
    else:
        print("No obvious warning signs detected.")
        print("This does NOT guarantee that the website is safe.")


# 2. PASSWORD STRENGTH CHECKER
def password_checker():

    print("\n--- PASSWORD STRENGTH CHECKER ---")

    password = input("Enter a password to evaluate: ")

    score = 0

    if len(password) >= 8:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    if score <= 2:
        print("Password strength: WEAK")
    elif score <= 4:
        print("Password strength: MODERATE")
    else:
        print("Password strength: STRONG")

    print("Strength score:", score, "/ 5")
    print("Tip: Use a unique password and enable MFA.")


# 3. SUSPICIOUS MESSAGE DETECTOR
def message_checker():

    print("\n--- SUSPICIOUS MESSAGE DETECTOR ---")

    message = input("Enter an email or SMS message: ").lower()

    suspicious_keywords = [
        "urgent",
        "click here",
        "verify your account",
        "otp",
        "password",
        "bank details",
        "prize",
        "won",
        "account blocked",
        "limited time",
        "send money",
        "immediately",
        "free gift"
    ]

    found = []

    for word in suspicious_keywords:
        if word in message:
            found.append(word)

    print("\nANALYSIS:")

    if found:
        print("Potential warning signs detected!")

        for word in found:
            print("⚠ Suspicious phrase:", word)

        print("Verify the message using the official organisation.")
    else:
        print("No listed warning phrases detected.")

    print("Note: This is a basic keyword checker, not a definitive verdict.")


# 4. CYBERSECURITY TIPS
def security_tips():

    print("\n--- CYBERSECURITY SAFETY TIPS ---")

    tips = [
        "Never share your OTP or PIN.",
        "Avoid clicking unknown links.",
        "Use strong and unique passwords.",
        "Enable two-factor authentication.",
        "Keep your software updated.",
        "Avoid downloading unknown attachments.",
        "Check website addresses carefully.",
        "Never share banking credentials."
    ]

    for i, tip in enumerate(tips, 1):
        print(f"{i}. {tip}")


# MAIN MENU
while True:

    print("\n" + "=" * 55)
    print("             MAIN MENU")
    print("=" * 55)

    print("1. Phishing URL Checker")
    print("2. Password Strength Checker")
    print("3. Suspicious Message Detector")
    print("4. Cybersecurity Safety Tips")
    print("5. Exit")

    choice = input("\nSelect an option (1-5): ")

    if choice == "1":
        phishing_checker()

    elif choice == "2":
        password_checker()

    elif choice == "3":
        message_checker()

    elif choice == "4":
        security_tips()

    elif choice == "5":
        print("\nThank you for using Cybersecurity Toolkit!")
        break

    else:
        print("Invalid choice. Please select 1-5.")
