import unittest
import os
import time
import shutil
import json
import auth_manager
import access_control
import crypto_manager

class TestSecuritySystem(unittest.TestCase):

    def setUp(self):
        # Reset environment
        if os.path.exists('users.json'):
            os.remove('users.json')
        auth_manager.save_users({})

        if os.path.exists('test_file.txt'):
            os.remove('test_file.txt')
        if os.path.exists('test_file.txt.enc'):
            os.remove('test_file.txt.enc')

        with open('test_file.txt', 'w') as f:
            f.write("Secret Data")

        self.key = crypto_manager.generate_key()

    def test_auth_flow(self):
        # Register
        success, msg = auth_manager.register_user('admin', 'pass123', 'ADMIN')
        self.assertTrue(success)

        # Login specific fields
        success, role = auth_manager.login('admin', 'pass123')
        self.assertTrue(success)
        self.assertEqual(role, 'ADMIN')

        # Bad Login
        success, msg = auth_manager.login('admin', 'wrong')
        self.assertFalse(success)

    def test_rbac(self):
        # Verify permissions
        self.assertTrue(access_control.can_access('ADMIN', 'register_user'))
        self.assertFalse(access_control.can_access('USER', 'register_user'))
        self.assertTrue(access_control.can_access('USER', 'encrypt'))

    def test_encryption_flow(self):
        # Encrypt
        success, msg = crypto_manager.encrypt_file('test_file.txt', self.key)
        self.assertTrue(success)
        self.assertTrue(os.path.exists('test_file.txt.enc'))

        # Check that it's actually encrypted (not plain text)
        with open('test_file.txt.enc', 'rb') as f:
            content = f.read()
        self.assertNotIn(b"Secret Data", content)

        # Decrypt
        success, msg = crypto_manager.decrypt_file('test_file.txt.enc', self.key)
        self.assertTrue(success)

        with open('test_file.txt', 'r') as f:
            content = f.read()
        self.assertEqual(content, "Secret Data")

    def test_brute_force_lockout(self):
        auth_manager.register_user('victim', 'pass', 'USER')

        # Fail 3 times
        auth_manager.login('victim', 'w1')
        auth_manager.login('victim', 'w2')
        auth_manager.login('victim', 'w3')

        # 4th time should be locked out (even with correct pass if implemented strictly,
        # or maybe we test that it returns lockout msg immediately)
        # auth_manager login check order: User exists -> Lockout check -> Password verify.
        # So even with correct password, it should fail if locked out.

        success, msg = auth_manager.login('victim', 'pass')
        self.assertFalse(success)
        self.assertIn("Account locked", msg)

if __name__ == '__main__':
    unittest.main()
