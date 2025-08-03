#!/usr/bin/env python3
"""
Test script to debug login issues and create test users
"""

import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from app.db.session import SessionLocal
from app.crud.crud_user import create_user, authenticate_user
from app.schemas.user import UserCreate
from app.utils.hashing import hash_password, verify_password

def test_password_hashing():
    """Test password hashing and verification"""
    print("Testing password hashing...")
    
    # Test password
    test_password = "testpassword123"
    
    # Hash the password
    hashed = hash_password(test_password)
    print(f"Original password: {test_password}")
    print(f"Hashed password: {hashed}")
    
    # Verify the password
    is_valid = verify_password(test_password, hashed)
    print(f"Password verification: {is_valid}")
    
    # Test with wrong password
    is_invalid = verify_password("wrongpassword", hashed)
    print(f"Wrong password verification: {is_invalid}")
    
    return hashed

def create_test_user():
    """Create a test user in the database"""
    print("\nCreating test user...")
    
    db = SessionLocal()
    try:
        # Check if user already exists
        from app.crud.crud_user import get_by_username
        existing_user = get_by_username(db, "testuser")
        
        if existing_user:
            print("Test user already exists!")
            return existing_user
        
        # Create test user
        user_data = UserCreate(
            username="testuser",
            password="password123",
            user_type="student"
        )
        
        user = create_user(db, user_data)
        print(f"Created test user: {user.username} (ID: {user.id})")
        return user
        
    except Exception as e:
        print(f"Error creating test user: {e}")
        return None
    finally:
        db.close()

def test_login():
    """Test login functionality"""
    print("\nTesting login...")
    
    db = SessionLocal()
    try:
        # Test with correct credentials
        user = authenticate_user(db, "testuser", "password123")
        if user:
            print(f"Login successful! User: {user.username}, Type: {user.user_type}")
        else:
            print("Login failed with correct credentials")
        
        # Test with wrong password
        user = authenticate_user(db, "testuser", "wrongpassword")
        if user:
            print("Login succeeded with wrong password (this is bad!)")
        else:
            print("Login correctly failed with wrong password")
            
    except Exception as e:
        print(f"Error during login test: {e}")
    finally:
        db.close()

def main():
    print("=== StudyPrime Login Test ===\n")
    
    # Test password hashing
    test_password_hashing()
    
    # Create test user
    user = create_test_user()
    
    if user:
        # Test login
        test_login()
    
    print("\n=== Test Complete ===")

if __name__ == "__main__":
    main() 