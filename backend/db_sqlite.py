"""
SQLite Database Setup for Wiki Quiz Generator
This provides a local SQLite database as an alternative to MySQL
"""

import sqlite3
import json
from datetime import datetime
import os

DB_FILE = "quiz_database.db"

def init_sqlite_database():
    """Initialize SQLite database and create tables"""
    try:
        conn = sqlite3.connect(DB_FILE)
        cursor = conn.cursor()
        
        # Create quizzes table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS quizzes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                url TEXT NOT NULL,
                article_title TEXT NOT NULL,
                article_summary TEXT,
                related_topics TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        
        # Create questions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                quiz_id INTEGER NOT NULL,
                question_text TEXT NOT NULL,
                options TEXT NOT NULL,
                correct_answer TEXT NOT NULL,
                explanation TEXT,
                difficulty TEXT,
                FOREIGN KEY (quiz_id) REFERENCES quizzes(id) ON DELETE CASCADE
            )
        """)
        
        conn.commit()
        conn.close()
        print(f"✓ SQLite database initialized: {DB_FILE}")
        return True
    except Exception as e:
        print(f"❌ Error initializing database: {e}")
        return False

def get_sqlite_connection():
    """Get SQLite connection"""
    return sqlite3.connect(DB_FILE)

def save_quiz_sqlite(url: str, article_data: dict, quiz_data: dict):
    """Save quiz to SQLite database"""
    try:
        conn = get_sqlite_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Insert quiz
        cursor.execute("""
            INSERT INTO quizzes (url, article_title, article_summary, related_topics)
            VALUES (?, ?, ?, ?)
        """, (
            url,
            article_data['title'],
            article_data['summary'],
            json.dumps(quiz_data.get('related_topics', []))
        ))
        
        quiz_id = cursor.lastrowid
        
        # Insert questions
        for question in quiz_data['questions']:
            cursor.execute("""
                INSERT INTO questions (quiz_id, question_text, options, correct_answer, explanation, difficulty)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (
                quiz_id,
                question['question'],
                json.dumps(question['options']),
                question['correct_answer'],
                question['explanation'],
                question['difficulty']
            ))
        
        conn.commit()
        conn.close()
        
        return quiz_id
    except Exception as e:
        print(f"Database error: {e}")
        raise

def get_quiz_sqlite(quiz_id: int):
    """Retrieve quiz from SQLite database"""
    try:
        conn = get_sqlite_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        # Get quiz info
        cursor.execute("SELECT * FROM quizzes WHERE id = ?", (quiz_id,))
        quiz = cursor.fetchone()
        
        if not quiz:
            return None
        
        # Get questions
        cursor.execute("SELECT * FROM questions WHERE quiz_id = ?", (quiz_id,))
        questions = cursor.fetchall()
        
        conn.close()
        
        # Format response
        return {
            'id': quiz['id'],
            'url': quiz['url'],
            'article_title': quiz['article_title'],
            'article_summary': quiz['article_summary'],
            'questions': [
                {
                    'question': q['question_text'],
                    'options': json.loads(q['options']),
                    'correct_answer': q['correct_answer'],
                    'explanation': q['explanation'],
                    'difficulty': q['difficulty']
                }
                for q in questions
            ],
            'related_topics': json.loads(quiz['related_topics']),
            'created_at': quiz['created_at']
        }
    except Exception as e:
        print(f"Database error: {e}")
        return None

def get_all_quizzes_sqlite():
    """Get all quizzes from SQLite database"""
    try:
        conn = get_sqlite_connection()
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        
        cursor.execute("""
            SELECT q.id, q.url, q.article_title, q.created_at, COUNT(qs.id) as question_count
            FROM quizzes q
            LEFT JOIN questions qs ON q.id = qs.quiz_id
            GROUP BY q.id
            ORDER BY q.created_at DESC
        """)
        
        quizzes = cursor.fetchall()
        conn.close()
        
        return [
            {
                'id': q['id'],
                'url': q['url'],
                'article_title': q['article_title'],
                'question_count': q['question_count'],
                'created_at': q['created_at']
            }
            for q in quizzes
        ]
    except Exception as e:
        print(f"Database error: {e}")
        return []

if __name__ == "__main__":
    print("Initializing SQLite database...")
    if init_sqlite_database():
        print("✅ Setup complete!")
    else:
        print("❌ Setup failed!")
