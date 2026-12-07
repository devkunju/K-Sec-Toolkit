
import string

def check_password():
    print("\n===== K-SEC PASSWORD CHECKER =====")

    password = input("Enter a password to test: ")

    score = 0

    if len(password) >= 8:
        score += 1

    if any(c.isupper() for c in password):
        score += 1

    if any(c.islower() for c in password):
        score += 1

    if any(c.isdigit() for c in password):
        score += 1

    if any(c in string.punctuation for c in password):
        score += 1

    print("\n===== SECURITY REPORT =====")

    if score <= 2:
        print("Strength: WEAK")
    elif score <= 4:
        print("Strength: MEDIUM")
    else:
        print("Strength: STRONG")

    print("Score:", score, "/ 5")


if __name__ == "__main__":
    check_password()
