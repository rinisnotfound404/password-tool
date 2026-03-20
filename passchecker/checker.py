import sys
import random

def check_password(password):
        score = 0

        if len(password) >= 8 :
                score += 1
        if any(c.isupper() for c in password):
                score += 1
        if any(c.islower() for c in password):
                score += 1
        if any(c.isdigit() for c in password):
                score += 1
        if any(c.isalnum() for c in password):
                score += 1

        if score <= 2:
                return("Weak")
        if score <= 6:
                return("Medium")
        else:
                return("Strong")


def enhance_password(password):
        enhanced = password

        if not any(c.isupper() for c in enhanced):
                enhanced = enhanced.capitalize()

        if not any(c.isdigit() for c in enhanced):
                enhanced += str(random.randint(1,9999))

        symbols = ["@", "#", "$", "%", "!"]
        if not any(c in symbols for c in enhanced):
                enhanced += random.choice(symbols)

        return enhanced

#----Main (recieves arg from bash)----

if __name__ == "__main__":
        mode = sys.argv[1]
        password = sys.argv[2]

        if mode == "check":
                print(check_password(password))
        elif mode == "enhance":
                print(enhance_password(password))