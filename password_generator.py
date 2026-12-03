import secrets
import string


def generate_password(length=16, use_upper=True, use_digits=True, use_symbols=True):
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    pools = [string.ascii_lowercase]
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(string.punctuation)

    # Guarantee at least one character from each selected pool
    password = [secrets.choice(pool) for pool in pools]

    all_chars = "".join(pools)
    password += [secrets.choice(all_chars) for _ in range(length - len(password))]

    secrets.SystemRandom().shuffle(password)
    return "".join(password)


if __name__ == "__main__":
    length = int(input("Password length (default 16): ") or 16)
    print("Generated password:", generate_password(length))