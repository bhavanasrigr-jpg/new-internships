import requests
import ssl
import socket
from urllib.parse import urlparse
from datetime import datetime

print("=" * 65)
print("             WEBSITE SECURITY CHECKER")
print("=" * 65)


# -----------------------------------------
# COMMON URL VALIDATION
# -----------------------------------------

def validate_url(url):

    url = url.strip()

    if not url.startswith(("https://", "http://")):
        url = "https://" + url

    parsed = urlparse(url)

    if not parsed.hostname:
        raise ValueError("Invalid website address")

    if parsed.scheme not in ("https", "http"):
        raise ValueError("Unsupported URL scheme")

    return url, parsed


# -----------------------------------------
# 1. HTTPS CHECKER
# -----------------------------------------

def https_checker():

    print("\n--- HTTPS SECURITY CHECKER ---")

    website = input("Enter website URL: ")

    try:
        url, parsed = validate_url(website)

        if parsed.scheme == "https":
            print("\nHTTPS: ENABLED")
            print("The website uses an encrypted connection.")
        else:
            print("\nHTTPS: NOT ENABLED")
            print("The website uses an unencrypted connection.")

    except ValueError as error:
        print("Error:", error)


# -----------------------------------------
# 2. SSL CERTIFICATE CHECKER
# -----------------------------------------

def ssl_checker():

    print("\n--- SSL/TLS CERTIFICATE CHECKER ---")

    website = input("Enter website domain: ").strip()

    if "://" in website:
        website = urlparse(website).hostname or ""

    if not website or "/" in website:
        print("Invalid domain.")
        return

    try:

        context = ssl.create_default_context()

        with socket.create_connection(
            (website, 443), timeout=10
        ) as connection:

            with context.wrap_socket(
                connection,
                server_hostname=website
            ) as secure_socket:

                certificate = secure_socket.getpeercert()

                print("\nCERTIFICATE INFORMATION")

                print(
                    "Issuer:",
                    certificate.get("issuer")
                )

                print(
                    "Subject:",
                    certificate.get("subject")
                )

                print(
                    "Valid From:",
                    certificate.get("notBefore")
                )

                print(
                    "Valid Until:",
                    certificate.get("notAfter")
                )

                print(
                    "TLS Version:",
                    secure_socket.version()
                )

                print("\nCertificate validation successful.")

    except Exception as error:

        print("\nUnable to verify certificate.")
        print("Reason:", error)


# -----------------------------------------
# 3. SECURITY HEADERS CHECKER
# -----------------------------------------

def security_headers_checker():

    print("\n--- SECURITY HEADERS CHECKER ---")

    website = input("Enter website URL: ")

    try:

        url, parsed = validate_url(website)

        if parsed.scheme != "https":
            print("Warning: Website does not use HTTPS.")

        response = requests.get(
            url,
            timeout=15,
            allow_redirects=True,
            headers={
                "User-Agent": "EducationalWebsiteSecurityChecker/1.0"
            }
        )

        headers = response.headers

        security_headers = {
            "Strict-Transport-Security":
                "Protects HTTPS connections",

            "Content-Security-Policy":
                "Helps control allowed content sources",

            "X-Content-Type-Options":
                "Helps prevent MIME-type sniffing",

            "X-Frame-Options":
                "Provides frame embedding protection",

            "Referrer-Policy":
                "Controls referrer information",

            "Permissions-Policy":
                "Controls access to selected browser features"
        }

        print("\nWEBSITE:", response.url)
        print("HTTP STATUS:", response.status_code)

        print("\nSECURITY HEADER ANALYSIS")

        present = 0
        missing = 0

        for header, description in security_headers.items():

            if header.lower() in {
                key.lower() for key in headers
            }:

                print("\n[FOUND]", header)
                print("Value:", headers.get(header))
                print("Purpose:", description)

                present += 1

            else:

                print("\n[MISSING]", header)
                print("Purpose:", description)

                missing += 1

        print("\nSUMMARY")
        print("Headers Found:", present)
        print("Headers Missing:", missing)

        print("\nNote: Missing headers do not automatically")
        print("mean that a website is vulnerable.")

    except requests.RequestException as error:

        print("Website request failed:", error)

    except ValueError as error:

        print("Invalid URL:", error)


# -----------------------------------------
# 4. WEBSITE SECURITY COMPARISON
# -----------------------------------------

def website_comparison():

    print("\n--- WEBSITE SECURITY COMPARISON ---")

    websites = []

    for i in range(3):

        website = input(
            f"\nEnter website {i + 1}: "
        )

        try:
            url, parsed = validate_url(website)

            if url in websites:
                print("This website was already entered.")
                return

            websites.append(url)

        except ValueError as error:
            print("Invalid website:", error)
            return

    results = []

    security_headers = [
        "Strict-Transport-Security",
        "Content-Security-Policy",
        "X-Content-Type-Options",
        "X-Frame-Options",
        "Referrer-Policy",
        "Permissions-Policy"
    ]

    for website in websites:

        print("\nChecking:", website)

        try:

            response = requests.get(
                website,
                timeout=15,
                allow_redirects=True,
                headers={
                    "User-Agent": "EducationalWebsiteSecurityChecker/1.0"
                }
            )

            headers = response.headers

            found = sum(
                1 for header in security_headers
                if header.lower() in {
                    key.lower() for key in headers
                }
            )

            https = urlparse(response.url).scheme == "https"

            results.append({
                "website": website,
                "https": https,
                "headers": found,
                "status": response.status_code
            })

        except requests.RequestException as error:

            print("Could not check:", error)

    print("\n" + "=" * 75)
    print("             SECURITY COMPARISON REPORT")
    print("=" * 75)

    print(
        f"{'Website':35} {'HTTPS':10} {'Headers':10} {'Status'}"
    )

    for result in results:

        print(
            f"{result['website'][:34]:35} "
            f"{str(result['https']):10} "
            f"{result['headers']}/6"
            f"{'':5} "
            f"{result['status']}"
        )

    print("=" * 75)

    if results:

        weakest = min(
            results,
            key=lambda item: (
                item["https"],
                item["headers"]
            )
        )

        print("\nWebsite with the fewest positive indicators:")
        print(weakest["website"])

        print("\nRecommended improvements:")

        print("1. Review TLS configuration and certificate validity.")

        print("2. Review and configure suitable security headers.")

        print("\nNote: This comparison is educational,")
        print("not a complete security assessment.")


# -----------------------------------------
# 5. SECURITY RECOMMENDATIONS
# -----------------------------------------

def security_recommendations():

    print("\n--- WEBSITE SECURITY RECOMMENDATIONS ---")

    recommendations = [

        "Use HTTPS for all website pages.",

        "Keep SSL/TLS certificates valid and updated.",

        "Use modern TLS protocol configurations.",

        "Configure a suitable Content-Security-Policy.",

        "Enable Strict-Transport-Security where appropriate.",

        "Configure X-Content-Type-Options.",

        "Review Referrer-Policy settings.",

        "Regularly review website security configuration.",

        "Update website software and dependencies.",

        "Monitor security alerts and certificate expiry."
    ]

    for i, recommendation in enumerate(
        recommendations, 1
    ):

        print(f"{i}. {recommendation}")


# -----------------------------------------
# MAIN MENU
# -----------------------------------------

while True:

    print("\n" + "=" * 65)

    print("                 MAIN MENU")

    print("=" * 65)

    print("1. HTTPS Checker")

    print("2. SSL Certificate Checker")

    print("3. Security Headers Checker")

    print("4. Compare Three Websites")

    print("5. Security Recommendations")

    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":

        https_checker()

    elif choice == "2":

        ssl_checker()

    elif choice == "3":

        security_headers_checker()

    elif choice == "4":

        website_comparison()

    elif choice == "5":

        security_recommendations()

    elif choice == "6":

        print("\nThank you for using Website Security Checker!")

        print("Stay Safe Online!")

        break

    else:

        print("\nInvalid choice. Please try again.")
