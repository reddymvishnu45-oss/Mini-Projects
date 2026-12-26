
import sqlite3
import base64
import secrets
import string
import json

from pathlib import Path
from getpass import getpass

from cryptography.fernet import Fernet, InvalidToken
from cryptography.hazmat.primitives.kdf.scrypt import Scrypt


DATABASE = Path(__file__).with_name("vault.db")


def initialize_database(conn):

    conn.execute("""
        CREATE TABLE IF NOT EXISTS metadata (
            id INTEGER PRIMARY KEY CHECK(id = 1),
            salt BLOB NOT NULL,
            verifier BLOB NOT NULL
        )
    """)

    conn.execute("""
        CREATE TABLE IF NOT EXISTS credentials (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            encrypted_data BLOB NOT NULL
        )
    """)

    conn.commit()


def derive_key(password, salt):

    kdf = Scrypt(
        salt=salt,
        length=32,
        n=2**17,
        r=8,
        p=1
    )

    key = kdf.derive(
        password.encode("utf-8")
    )

    return base64.urlsafe_b64encode(key)


def authenticate(conn):

    record = conn.execute(
        "SELECT salt, verifier FROM metadata WHERE id = 1"
    ).fetchone()

    if record is None:

        existing = conn.execute(
            "SELECT COUNT(*) FROM credentials"
        ).fetchone()[0]

        if existing:
            raise ValueError(
                "Vault metadata is missing. Restore your backup."
            )

        print("\nCreate your master password.")

        password = getpass("Master password: ")

        if len(password) < 12:

            raise ValueError(
                "Use at least 12 characters for your master password."
            )

        confirm = getpass("Confirm master password: ")

        if password != confirm:

            raise ValueError("Passwords do not match.")

        salt = secrets.token_bytes(16)

        key = derive_key(password, salt)

        cipher = Fernet(key)

        verifier = cipher.encrypt(
            b"PASSWORD_VAULT_VERIFIED"
        )

        with conn:

            conn.execute(
                "INSERT INTO metadata VALUES (1, ?, ?)",
                (salt, verifier)
            )

        print("[SUCCESS] Password vault created.")

        return cipher

    salt, verifier = record

    for attempt in range(3):

        password = getpass("Enter master password: ")

        cipher = Fernet(
            derive_key(password, salt)
        )

        try:

            result = cipher.decrypt(verifier)

            if result != b"PASSWORD_VAULT_VERIFIED":

                raise InvalidToken()

            print("[SUCCESS] Vault unlocked.")

            return cipher

        except InvalidToken:

            print("[ERROR] Incorrect password or invalid vault.")

            print(
                f"Remaining attempts: {2 - attempt}"
            )

    raise PermissionError("Authentication failed.")


def generate_password(length=20):

    if not 16 <= length <= 128:

        raise ValueError(
            "Password length must be between 16 and 128."
        )

    characters = (
        string.ascii_letters +
        string.digits +
        "!@#$%^&*()-_=+"
    )

    return "".join(
        secrets.choice(characters)
        for _ in range(length)
    )


def get_credentials():

    website = input("Website or application: ").strip()

    username = input("Username or email: ").strip()

    password = getpass("Password: ")

    if not website or not username or not password:

        raise ValueError("All fields are required.")

    return {
        "website": website,
        "username": username,
        "password": password
    }


def encrypt_credentials(cipher, credentials):

    data = json.dumps(credentials)

    return cipher.encrypt(
        data.encode("utf-8")
    )


def decrypt_credentials(cipher, encrypted_data):

    data = cipher.decrypt(encrypted_data)

    return json.loads(
        data.decode("utf-8")
    )


def add_password(conn, cipher):

    credentials = get_credentials()

    encrypted_data = encrypt_credentials(
        cipher,
        credentials
    )

    with conn:

        conn.execute("""
            INSERT INTO credentials (encrypted_data)
            VALUES (?)
        """, (encrypted_data,))

    print("[SUCCESS] Credentials encrypted and saved.")


def view_accounts(conn, cipher):

    records = conn.execute("""
        SELECT id, encrypted_data
        FROM credentials
        ORDER BY id
    """).fetchall()

    if not records:

        print("No saved accounts.")

        return

    print("\n" + "=" * 65)

    print(
        f"{'ID':<6}"
        f"{'Website':<25}"
        f"{'Username':<25}"
        f"{'Password':<10}"
    )

    print("-" * 65)

    for account_id, encrypted_data in records:

        try:

            data = decrypt_credentials(
                cipher,
                encrypted_data
            )

            print(
                f"{account_id:<6}"
                f"{data['website'][:24]:<25}"
                f"{data['username'][:24]:<25}"
                f"{'********':<10}"
            )

        except InvalidToken:

            print(f"[ERROR] Account {account_id} cannot be decrypted.")

    print("=" * 65)


def get_record(conn, account_id):

    record = conn.execute("""
        SELECT encrypted_data
        FROM credentials
        WHERE id = ?
    """, (account_id,)).fetchone()

    if record is None:

        raise ValueError("Account not found.")

    return record[0]


def reveal_password(conn, cipher):

    account_id = int(input("Enter account ID: "))

    encrypted_data = get_record(conn, account_id)

    data = decrypt_credentials(
        cipher,
        encrypted_data
    )

    confirm = input(
        "Display password on screen? (y/n): "
    ).strip().lower()

    if confirm != "y":

        print("[CANCELLED]")

        return

    print(f"Website : {data['website']}")
    print(f"Username: {data['username']}")
    print(f"Password: {data['password']}")


def update_password(conn, cipher):

    account_id = int(input("Enter account ID: "))

    get_record(conn, account_id)

    credentials = get_credentials()

    encrypted_data = encrypt_credentials(
        cipher,
        credentials
    )

    with conn:

        conn.execute("""
            UPDATE credentials
            SET encrypted_data = ?
            WHERE id = ?
        """, (encrypted_data, account_id))

    print("[SUCCESS] Account updated.")


def delete_password(conn, cipher):

    account_id = int(input("Enter account ID: "))

    encrypted_data = get_record(conn, account_id)

    data = decrypt_credentials(
        cipher,
        encrypted_data
    )

    confirm = input(
        f"Delete account '{data['website']}'? (y/n): "
    ).strip().lower()

    if confirm != "y":

        print("[CANCELLED] Deletion cancelled.")

        return

    with conn:

        conn.execute(
            "DELETE FROM credentials WHERE id = ?",
            (account_id,)
        )

    print("[SUCCESS] Credentials deleted.")


def display_menu():

    print("\n" + "=" * 45)
    print("             PASSWORD MANAGER")
    print("=" * 45)

    print("1. Add credentials")
    print("2. View saved accounts")
    print("3. Reveal password")
    print("4. Update credentials")
    print("5. Delete credentials")
    print("6. Generate password")
    print("7. Lock vault and exit")

    print("=" * 45)


def main():

    conn = None

    try:

        conn = sqlite3.connect(DATABASE)

        initialize_database(conn)

        cipher = authenticate(conn)

        while True:

            display_menu()

            try:

                choice = input("Enter choice: ").strip()

                if choice == "1":

                    add_password(conn, cipher)

                elif choice == "2":

                    view_accounts(conn, cipher)

                elif choice == "3":

                    reveal_password(conn, cipher)

                elif choice == "4":

                    update_password(conn, cipher)

                elif choice == "5":

                    delete_password(conn, cipher)

                elif choice == "6":

                    length = int(
                        input("Password length (16-128): ")
                    )

                    print(
                        f"Generated password: "
                        f"{generate_password(length)}"
                    )

                elif choice == "7":

                    print("[LOCKED] Vault closed.")

                    break

                else:

                    print("[ERROR] Invalid choice.")

            except ValueError as e:

                print(f"[INVALID INPUT] {e}")

            except InvalidToken:

                print("[DECRYPTION ERROR] Invalid encrypted data.")

            except sqlite3.Error as e:

                conn.rollback()

                print(f"[DATABASE ERROR] {e}")

            except Exception as e:

                conn.rollback()

                print(f"[UNEXPECTED ERROR] {type(e).__name__}")

    except KeyboardInterrupt:

        print("\n[CANCELLED] Program stopped.")

    except (PermissionError, ValueError, sqlite3.Error) as e:

        print(f"[ERROR] {e}")

    except Exception as e:

        print(f"[ERROR] {type(e).__name__}")

    finally:

        if conn is not None:

            conn.close()

        print("\nProgram terminated.")


if __name__ == "__main__":

    main()
