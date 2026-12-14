password = input("Enter a password: ")

checks = {
    "At least 8 characters": len(password) >= 8,
    "Contains uppercase": any(c.isupper() for c in password),
    "Contains lowercase": any(c.islower() for c in password),
    "Contains a digit": any(c.isdigit() for c in password),
    "Contains a special character": any(
        not c.isalnum() for c in password
    )
}

score = 0

for rule, passed in checks.items():
    print(rule, ":", "Passed" if passed else "Failed")
    score += passed

print("Strength Score:", score, "/ 5")