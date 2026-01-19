import sys
import os
import getpass
import auth_manager
import access_control
import crypto_manager
import base64

# Simple key management simulation:
# In a real app, keys would be protected by the user's password.
# Here we will generate a key per session or load a static one for demo purposes.
KEY_FILE = 'master.key'

def load_or_create_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, 'rb') as f:
            return f.read()
    else:
        key = crypto_manager.generate_key()
        with open(KEY_FILE, 'wb') as f:
            f.write(key)
        print("Generated new master key.")
        return key

MASTER_KEY = load_or_create_key()

def clear_screen():
    """Clears the terminal screen."""
    os.system('cls' if os.name == 'nt' else 'clear')

def pause():
    """Waits for user input to continue."""
    input("\nPress Enter to continue...")

def print_header(title="Secure File System"):
    print("\n" + "=" * 40)
    print(f"{title.center(40)}")
    print("=" * 40)

def print_menu(role, current_user):
    print_header(f"User: {current_user} ({role})")
    print("1. Encrypt File")
    print("2. Decrypt File")
    if role == 'ADMIN':
        print("3. Register New User")
        print("4. View Audit Logs (Simulated)")
    print("0. Logout")
    print("-" * 40)

def main():
    current_user = None
    role = None

    while True:
        clear_screen()

        if not current_user:
            print_header("OS Protection Project")
            print("1. Login")
            print("2. Register (First Admin)")
            print("3. Exit")
            print("-" * 40)
            choice = input("Select option: ")

            if choice == '1':
                user = input("Username: ")
                pwd = getpass.getpass("Password: ")
                success, result = auth_manager.login(user, pwd)
                if success:
                    current_user = user
                    role = result
                    print(f"Logged in as {user} ({role})")
                    # No pause needed here really, but good to show success message?
                    # Actually better to just go straight to menu.
                else:
                    print(f"\n[!] Login Failed: {result}")
                    pause()

            elif choice == '2':
                # Allow creating FIRST admin if no users exist, or just for demo
                users = auth_manager.load_users()
                if not users:
                    print("\nRegistering Initial Admin Account")
                    user = input("Username: ")
                    pwd = getpass.getpass("Password: ")
                    success, msg = auth_manager.register_user(user, pwd, 'ADMIN')
                    print(f"\n{msg}")
                else:
                    print("\n[!] Registration is restricted to Admins. Please login first.")
                pause()

            elif choice == '3':
                print("\nGoodbye!")
                sys.exit()
            else:
                print("\n[!] Invalid option.")
                pause()

        else:
            print_menu(role, current_user)
            choice = input("Select option: ")

            if choice == '1':
                if access_control.can_access(role, 'encrypt'):
                    filepath = input("Enter file path to encrypt: ")
                    success, msg = crypto_manager.encrypt_file(filepath, MASTER_KEY)
                    print(f"\n{msg}")
                else:
                    print("\n[!] Access Denied.")
                pause()

            elif choice == '2':
                if access_control.can_access(role, 'decrypt'):
                    filepath = input("Enter file path to decrypt (.enc): ")
                    success, msg = crypto_manager.decrypt_file(filepath, MASTER_KEY)
                    print(f"\n{msg}")
                else:
                    print("\n[!] Access Denied.")
                pause()

            elif choice == '3':
                if role == 'ADMIN':
                    print("\nRegistering New User")
                    new_user = input("Username: ")
                    new_pwd = getpass.getpass("Password: ")
                    new_role = input("Role (USER/ADMIN): ").upper()
                    if new_role not in ['USER', 'ADMIN']:
                        print("Invalid role. Defaulting to USER.")
                        new_role = 'USER'
                    success, msg = auth_manager.register_user(new_user, new_pwd, new_role)
                    print(f"\n{msg}")
                else:
                    print("\n[!] Invalid option.")
                pause()

            elif choice == '4':
                if role == 'ADMIN':
                    print("\n[Log] User 'admin' accessed log viewer.")
                    print("[Log] System integrity check: OK.")
                else:
                    print("\n[!] Invalid option.")
                pause()

            elif choice == '0':
                print("\nLogging out...")
                current_user = None
                role = None
                # No pause needed, goes back to main screen
            else:
                print("\n[!] Invalid option.")
                pause()

if __name__ == "__main__":
    main()
