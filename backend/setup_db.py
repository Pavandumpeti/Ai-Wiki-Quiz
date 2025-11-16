#!/usr/bin/env python
"""
MySQL Database Setup Script
This script helps set up the MySQL database for the Wiki Quiz Generator
"""

import mysql.connector
from mysql.connector import Error
import sys

# Database configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # Root user to create database
    'password': 'root_password_123',  # Change if needed
}

def create_database_and_user():
    """Create database and user for the application"""
    try:
        # Connect as root
        connection = mysql.connector.connect(**DB_CONFIG)
        cursor = connection.cursor()
        
        print("✓ Connected to MySQL server")
        
        # Create database
        cursor.execute("CREATE DATABASE IF NOT EXISTS wiki_quiz_db")
        print("✓ Database 'wiki_quiz_db' created/verified")
        
        # Create user
        cursor.execute("CREATE USER IF NOT EXISTS 'quiz_user'@'localhost' IDENTIFIED BY 'quiz_password_123'")
        print("✓ User 'quiz_user' created/verified")
        
        # Grant privileges
        cursor.execute("GRANT ALL PRIVILEGES ON wiki_quiz_db.* TO 'quiz_user'@'localhost'")
        cursor.execute("FLUSH PRIVILEGES")
        print("✓ Privileges granted")
        
        connection.commit()
        cursor.close()
        connection.close()
        
        print("\n✅ Database setup complete!")
        print("You can now run the application.")
        return True
        
    except Error as e:
        print(f"❌ Error: {e}")
        return False

def test_connection():
    """Test connection with application credentials"""
    try:
        connection = mysql.connector.connect(
            host='localhost',
            user='quiz_user',
            password='quiz_password_123',
            database='wiki_quiz_db'
        )
        cursor = connection.cursor()
        cursor.execute("SELECT 1")
        connection.close()
        print("✓ Connection test successful!")
        return True
    except Error as e:
        print(f"❌ Connection test failed: {e}")
        return False

if __name__ == "__main__":
    print("=" * 50)
    print("MySQL Database Setup for Wiki Quiz Generator")
    print("=" * 50)
    print()
    
    if len(sys.argv) > 1 and sys.argv[1] == "test":
        print("Testing connection with application credentials...")
        test_connection()
    else:
        print("Setting up database and user...")
        print()
        create_database_and_user()
