import re


COMMON_PASSWORDS = {
"123456", "password", "12345678", "qwerty", "abc123",
"111111", "123123", "admin", "letmein"
}




def score_password(pw: str) -> (int, list):
        score = 0
        reasons = []
        if len(pw) >= 8:
            score += 1
        else:
            reasons.append("Use at least 8 characters")


        if re.search(r"[a-z]", pw):
            score += 1
        else:
            reasons.append("Add lowercase letters")


        if re.search(r"[A-Z]", pw):
            score += 1
        else:
            reasons.append("Add uppercase letters")


        if re.search(r"\d", pw):
            score += 1
        else:
            reasons.append("Add digits")


        if re.search(r"[^A-Za-z0-9]", pw):
            score += 1
        else:
            reasons.append("Add special characters (e.g. !@#$%)")


        if pw.lower() in COMMON_PASSWORDS:
            reasons.append("Password is a commonly used password — choose something unique")
            score = max(0, score - 2)


        return score, reasons




def interpret_score(score: int) -> str:
    if score >= 4:
        return "Strong"
    if score == 3:
        return "Moderate"
    return "Weak"




def check_password_interactive():
    pw = input("Enter password to check: ")
    score, reasons = score_password(pw)
    print(f"Score: {score}/5 — {interpret_score(score)}")
    if reasons:
        print("Suggestions:")
        for r in reasons:
            print(" - ", r)




if __name__ == '__main__':
    check_password_interactive()