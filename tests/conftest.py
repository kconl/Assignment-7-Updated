# Test configuration and fixtures for Flask app
import pytest
import os
import tempfile
import sqlite3
from flask import Flask
import sys

# Add the flask_app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'flask_app'))

# Import Flask app and DAL functions
from app import app as flask_app
from DAL import saveProjectsDB, getAllProjects

@pytest.fixture
def app():
    """Create and configure a new app instance for each test."""
    # Create a temporary file to serve as the database
    db_fd, flask_app.config['DATABASE'] = tempfile.mkstemp()
    flask_app.config['TESTING'] = True
    
    # Create test database
    with flask_app.app_context():
        conn = sqlite3.connect(flask_app.config['DATABASE'])
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                Title TEXT NOT NULL,
                Description TEXT,
                ImageFileName TEXT
            )
        ''')
        conn.commit()
        conn.close()
    
    yield flask_app
    
    # Clean up
    os.close(db_fd)
    os.unlink(flask_app.config['DATABASE'])

@pytest.fixture
def client(app):
    """A test client for the app."""
    return app.test_client()

@pytest.fixture
def runner(app):
    """A test runner for the app's Click commands."""
    return app.test_cli_runner()

@pytest.fixture
def test_db():
    """Create a temporary test database."""
    db_fd, db_path = tempfile.mkstemp()
    
    # Create test database with schema
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS projects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            Title TEXT NOT NULL,
            Description TEXT,
            ImageFileName TEXT
        )
    ''')
    
    # Insert test data
    test_projects = [
        ('Test Project 1', 'This is a test project description', 'test1.png'),
        ('Test Project 2', 'Another test project', 'test2.png'),
        ('Project Without Image', 'No image for this project', ''),
    ]
    
    cursor.executemany(
        'INSERT INTO projects (Title, Description, ImageFileName) VALUES (?, ?, ?)',
        test_projects
    )
    conn.commit()
    conn.close()
    
    yield db_path
    
    # Clean up
    os.close(db_fd)
    os.unlink(db_path)
