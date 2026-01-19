# OS Protection Project

A security mechanism implementation for an Operating System Security/Protection Project. This system demonstrates **AES Encryption**, **Role-Based Access Control (RBAC)**, and **Brute-force protection**.

## Features

- **Encryption**: Uses AES-GCM (256-bit) to securely encrypt and decrypt files.
- **Access Control**: Role-Based Access Control (RBAC) separates 'USER' and 'ADMIN' capabilities.
    - **Admins**: Can register users, view logs, encrypt, and decrypt.
    - **Users**: Can only encrypt and decrypt files.
- **Security**:
    - Passwords are hashed using **Argon2**.
    - Account lockout after 3 consecutive failed login attempts (Brute-force protection).
- **Interface**: improved CLI with clear screen and secure input masking.

## Prerequisites

- Python 3.8 or higher.
- `pip` package manager.

## Installation

1. **Clone or Navigate** to the project directory.
2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *(Ensure you have `argon2-cffi` and `cryptography` installed)*

## Usage

### Running on Windows
Open a terminal (Command Prompt or PowerShell) in the project folder and run:
```powershell
python main.py
```

### Running on WSL (Windows Subsystem for Linux)
If you are using WSL, you can access your Windows files via the `/mnt/` mount point.

1. **Navigate to the project**:
   Assuming your project is in `D:\workSpace\cse-project\os-protection`, type:
   ```bash
   cd /mnt/d/workSpace/cse-project/os-protection
   ```

2. **Install Dependencies (in WSL)**:
   You might need to install dependencies specifically for your WSL Python environment, even if they are installed on Windows.
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Application**:
   ```bash
   python3 main.py
   ```
   *Note: If `python` command is not found, try `python3`.*

### Troubleshooting WSL Issues

- **"Module not found"**: This means the libraries aren't installed in your WSL Linux distribution. Run the `pip install` command *inside* the WSL terminal.
- **"Permission denied"**: Check file permissions using `ls -l`. You may need to `chmod +x main.py` or run with `sudo` (though not recommended for this script).
- **"Clear screen not working"**: The script uses `os.system('clear')` for Linux/WSL, which should work. Ensure your terminal type is standard (e.g., `xterm-256color`).

## Project Structure

- `main.py`: Entry point and CLI interface.
- `auth_manager.py`: Handles login, registration, and password hashing.
- `crypto_manager.py`: Handles AES encryption and decryption.
- `access_control.py`: Defines and checks role permissions.
- `test_system.py`: Automated tests for the system.
