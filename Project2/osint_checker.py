import re
import socket
from typing import Optional


EMAIL_REGEX = re.compile(r"^[\w\.-]+@[\w\.-]+\.\w{2,}$")




def is_valid_email(email: str) -> bool:
    return bool(EMAIL_REGEX.match(email))




def domain_lookup(domain: str) -> Optional[str]:
    try:
        return socket.gethostbyname(domain)
    except Exception:
        return None




def interactive_email_check():
    s = input("Enter email or username to validate: ").strip()
    if '@' in s:
        print("Detected email format.")
        valid = is_valid_email(s)
        print("Valid email format:" , valid)
        if valid:
            domain = s.split('@', 1)[1]
            ip = domain_lookup(domain)
            if ip:
                print(f"Domain {domain} resolves to {ip}")
            else:
                print(f"Could not resolve domain: {domain}")
    else:
        print("No @ found — treating as username. Basic checks:")
        print(" - Length between 3 and 30: ", 3 <= len(s) <= 30)
        print(" - Contains only allowed chars: ", bool(re.match(r'^[A-Za-z0-9_.-]+$', s)))




if __name__ == '__main__':
    interactive_email_check()