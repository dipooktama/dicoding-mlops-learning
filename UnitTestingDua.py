import time
import unittest

def db_connect():
    print("connecting to db...")
    time.sleep(0.5)
    print("[db connected]")

def db_disconnect(db):
    print("[db disconnected {}]".format(db))

class User:
    username = ""
    is_active = False

    def __init__(self, db, username):
        self.username = username

    def activate(self):
        self.is_active = True

class TestUser(unittest.TestCase):
    def setUp(self):
        """This is part of Test Fixture, specifically to setting things up before each test case runs."""
        self.db = db_connect()
        self.dicoding = User(self.db, "dicoding")

    def tearDown(self):
        db_disconnect(self.db)

    def test_user_default_not_active(self):
        """Test Case 1: checking that on default, user is not active"""
        self.assertFalse(self.dicoding.is_active)

    def test_user_is_active(self):
        """Test Case 2: checking that user is active"""
        self.dicoding.activate()
        self.assertTrue(self.dicoding.is_active)

if __name__ == '__main__':
    unittest.main()