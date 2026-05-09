import secrets
import string


def generate_password(
    length=16,
    use_upper=True,
    use_lower=True,
    use_digits=True,
    use_symbols=True
):
    upper = string.ascii_uppercase if use_upper else ""
    lower = string.ascii_lowercase if use_lower else ""
    digits = string.digits if use_digits else ""
    symbols = "!@#$%^&*()-_=+[]{};:,.<>?" if use_symbols else ""

    all_chars = upper + lower + digits + symbols

    if not all_chars:
        raise ValueError("At least one character type must be selected.")

    password = []

    # Ensure at least one character from each selected type
    if use_upper:
        password.append(secrets.choice(upper))

    if use_lower:
        password.append(secrets.choice(lower))

    if use_digits:
        password.append(secrets.choice(digits))

    if use_symbols:
        password.append(secrets.choice(symbols))

    # Fill remaining length
    while len(password) < length:
        password.append(secrets.choice(all_chars))

    # Shuffle securely
    secrets.SystemRandom().shuffle(password)

    return "".join(password)


# Generate multiple strong passwords
print("\nStrong Password Suggestions:\n")

for i in range(5):
    print(f"{i+1}. {generate_password(18)}")
