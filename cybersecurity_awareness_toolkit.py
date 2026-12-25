import re

# ==========================================
# CYBERSECURITY AWARENESS TOOLKIT
# WEEK 4 INTERNSHIP PROJECT
# ==========================================

print("=" * 60)
print("       CYBERSECURITY AWARENESS TOOLKIT")
print("=" * 60)


# ==========================================
# 1. DATA BREACH AWARENESS
# ==========================================

def data_breach_awareness():

    print("\n========== DATA BREACH AWARENESS ==========")

    print("""
REAL-WORLD INCIDENT: AIR INDIA DATA BREACH (2021)

Company: Air India

Affected Passengers: Approximately 4.5 million

Incident:
Air India's passenger data processor, SITA,
experienced a cyberattack.

Information affected:
1. Passenger names
2. Date of birth
3. Contact information
4. Passport information
5. Ticket information
6. Frequent flyer details
7. Some credit-card information

Security Lessons:
1. Protect customer information.
2. Use strong authentication.
3. Monitor third-party service providers.
4. Maintain secure backups.
5. Notify affected customers.
6. Conduct regular security assessments.

Note:
This is an educational summary of the incident.
""")


# ==========================================
# 2. PASSWORD SECURITY CHECKER
# ==========================================

def password_checker():

    print("\n========== PASSWORD SECURITY CHECKER ==========")

    password = input("Enter a SAMPLE password to check: ")

    score = 0

    if len(password) >= 12:
        score += 1

    if re.search(r"[A-Z]", password):
        score += 1

    if re.search(r"[a-z]", password):
        score += 1

    if re.search(r"[0-9]", password):
        score += 1

    if re.search(r"[^A-Za-z0-9]", password):
        score += 1

    print("\nPassword Assessment:")

    if score <= 2:
        print("Rating: Needs improvement")

    elif score <= 4:
        print("Rating: Good")

    else:
        print("Rating: Strong")

    print("Security score:", score, "/5")

    print("\nRecommendations:")
    print("- Use a long, unique password.")
    print("- Avoid personal information.")
    print("- Never reuse passwords.")
    print("- Enable multi-factor authentication.")

    print("\nUse only a fictional sample password.")
    print("Never enter your real account password.")


# ==========================================
# 3. PHISHING EMAIL DETECTOR
# ==========================================

def phishing_detector():

    print("\n========== PHISHING EMAIL DETECTOR ==========")

    message = input("Enter a SAMPLE email or message: ")

    suspicious_words = [
        "urgent",
        "verify your account",
        "click here",
        "password",
        "free prize",
        "account suspended",
        "bank details",
        "confirm immediately",
        "claim your reward",
        "limited time"
    ]

    message_lower = message.lower()

    detected = []

    for word in suspicious_words:

        if word in message_lower:
            detected.append(word)

    print("\nPHISHING ANALYSIS")

    if detected:

        print("Warning: Suspicious indicators detected!")

        print("\nDetected indicators:")

        for word in detected:
            print("-", word)

        print("\nRecommendation:")
        print("Do not click unknown links.")
        print("Verify the sender through an official channel.")
        print("Report suspicious messages.")

    else:

        print("No listed suspicious keywords detected.")

        print("This does not guarantee that the message is safe.")


# ==========================================
# 4. CYBERSECURITY POLICY GENERATOR
# ==========================================

def cybersecurity_policy():

    print("\n========== OFFICE CYBERSECURITY POLICY ==========")

    print("""
OFFICE NAME: SMALL OFFICE
EMPLOYEES: 20

1. PASSWORD POLICY

- Use strong and unique passwords.
- Never share passwords.
- Enable MFA wherever available.
- Use an approved password manager.

2. EMAIL SECURITY

- Do not open suspicious attachments.
- Avoid clicking unknown links.
- Verify unexpected requests.
- Report phishing emails.

3. WI-FI SECURITY

- Use WPA2 or WPA3.
- Use a strong Wi-Fi password.
- Change default router credentials.
- Keep guest Wi-Fi separate.

4. SOFTWARE UPDATES

- Update operating systems regularly.
- Install security updates.
- Use trusted software sources.
- Maintain antivirus protection.

5. BACKUP POLICY

- Back up important files regularly.
- Store backups securely.
- Keep a separate backup copy.
- Test data recovery periodically.

6. INCIDENT REPORTING

- Report suspicious activities immediately.
- Report lost devices.
- Inform the IT administrator.
- Follow the incident response procedure.

=========================================
END OF OFFICE CYBERSECURITY POLICY
=========================================
""")


# ==========================================
# 5. CYBERSECURITY AWARENESS QUIZ
# ==========================================

def awareness_quiz():

    print("\n========== CYBERSECURITY AWARENESS QUIZ ==========")

    questions = [

        {
            "question": "1. What is a data breach?",
            "options": [
                "A. Software update",
                "B. Unauthorized access to information",
                "C. Data backup",
                "D. Installing applications"
            ],
            "answer": "B"
        },

        {
            "question": "2. What is phishing?",
            "options": [
                "A. Online shopping",
                "B. Data storage",
                "C. Fraudulent attempt to steal information",
                "D. Software installation"
            ],
            "answer": "C"
        },

        {
            "question": "3. What does HTTPS provide?",
            "options": [
                "A. Encrypted communication",
                "B. Free internet",
                "C. Unlimited storage",
                "D. Antivirus"
            ],
            "answer": "A"
        },

        {
            "question": "4. What is MFA?",
            "options": [
                "A. File management",
                "B. Multiple file access",
                "C. Internet connection",
                "D. Multi-factor authentication"
            ],
            "answer": "D"
        },

        {
            "question": "5. What should you do with suspicious emails?",
            "options": [
                "A. Open attachments",
                "B. Report them",
                "C. Share them",
                "D. Reply with passwords"
            ],
            "answer": "B"
        },

        {
            "question": "6. Why are software updates important?",
            "options": [
                "A. Delete files",
                "B. Reduce storage",
                "C. Fix security weaknesses",
                "D. Share information"
            ],
            "answer": "C"
        },

        {
            "question": "7. Why are backups important?",
            "options": [
                "A. Recover lost information",
                "B. Increase spam",
                "C. Share passwords",
                "D. Disable security"
            ],
            "answer": "A"
        },

        {
            "question": "8. Which Wi-Fi security is recommended?",
            "options": [
                "A. Open Wi-Fi",
                "B. No password",
                "C. Public sharing",
                "D. WPA2 or WPA3"
            ],
            "answer": "D"
        },

        {
            "question": "9. What is a password manager?",
            "options": [
                "A. Antivirus",
                "B. Tool to securely store passwords",
                "C. Web browser",
                "D. Search engine"
            ],
            "answer": "B"
        },

        {
            "question": "10. What should you do after noticing a data leak?",
            "options": [
                "A. Ignore it",
                "B. Delete everything",
                "C. Report it immediately",
                "D. Share it online"
            ],
            "answer": "C"
        }

    ]

    score = 0

    for question in questions:

        print("\n" + question["question"])

        for option in question["options"]:
            print(option)

        answer = input("Enter your answer (A/B/C/D): ").upper().strip()

        if answer == question["answer"]:

            print("Correct answer!")
            score += 1

        else:

            print("Incorrect answer.")
            print("Correct answer:", question["answer"])

    print("\n========== QUIZ RESULT ==========")

    print("Total Questions:", len(questions))

    print("Correct Answers:", score)

    print("Incorrect Answers:", len(questions) - score)

    print("Final Score:", score, "/10")

    percentage = (score / len(questions)) * 100

    print("Percentage:", percentage, "%")

    if score >= 8:
        print("Excellent cybersecurity awareness!")

    elif score >= 5:
        print("Good effort! Keep learning.")

    else:
        print("Please improve your cybersecurity knowledge.")


# ==========================================
# MAIN MENU
# ==========================================

while True:

    print("\n" + "=" * 60)

    print("              MAIN MENU")

    print("=" * 60)

    print("1. Data Breach Awareness")

    print("2. Password Security Checker")

    print("3. Phishing Email Detector")

    print("4. Office Cybersecurity Policy")

    print("5. Cybersecurity Awareness Quiz")

    print("6. Exit")

    choice = input("\nEnter your choice (1-6): ")

    if choice == "1":

        data_breach_awareness()

    elif choice == "2":

        password_checker()

    elif choice == "3":

        phishing_detector()

    elif choice == "4":

        cybersecurity_policy()

    elif choice == "5":

        awareness_quiz()

    elif choice == "6":

        print("\nThank you for using Cybersecurity Awareness Toolkit!")

        print("Stay Safe Online!")

        break

    else:

        print("\nInvalid choice. Please try again.")
