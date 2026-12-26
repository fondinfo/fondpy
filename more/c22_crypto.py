#!/usr/bin/env python3
"""
@author  Michele Tomaiuolo - https://tomamic.github.io/
@license This software is free - https://opensource.org/license/mit
"""
import hashlib
import secrets


def caesar(text: str, shift: int) -> str:
    out = []
    for c in text.upper():
        if "A" <= c <= "Z":
            out.append(chr((ord(c) - ord("A") + shift) % 26 + ord("A")))
        else:
            out.append(c)
    return "".join(out)


def rsa_demo():
    # Piccoli numeri primi (solo a scopo didattico!)
    p, q = 61, 53
    n = p * q                     # modulo pubblico = 3233
    phi = (p - 1) * (q - 1)       # 3120
    e = 17                        # esponente pubblico (coprimo con phi)
    d = pow(e, -1, phi)           # esponente privato = 2753

    msg = 65                      # es. codice ASCII di 'A'
    cipher = pow(msg, e, n)       # cifratura con chiave pubblica (e, n)
    plain = pow(cipher, d, n)     # decifratura con chiave privata (d, n)
    return (e, n), (d, n), msg, cipher, plain


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = secrets.token_bytes(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt, dk


def verify_password(password: str, salt: bytes, dk: bytes) -> bool:
    _, check = hash_password(password, salt)
    return secrets.compare_digest(check, dk)


def main():
    c = caesar("INFORMATICA", 3)
    print("Cesare (+3):", c, "->", caesar(c, -3))

    pub, priv, msg, cipher, plain = rsa_demo()
    print(f"RSA pub={pub}, priv={priv}: {msg} -> {cipher} -> {plain}")

    digest = hashlib.sha256(b"ciao mondo").hexdigest()
    print("SHA-256('ciao mondo'):", digest[:24] + "...")

    salt, dk = hash_password("s3gr3t0!")
    print("Password OK:", verify_password("s3gr3t0!", salt, dk),
          "| Errata:", verify_password("123456", salt, dk))


if __name__ == "__main__":
    main()
