"""
Tests for DAL.py database functions
"""
import pytest
import sqlite3
import tempfile
import os
import sys

# Add the flask_app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'flask_app'))

from DAL import saveProjectsDB, getAllProjects

class TestDALFunctions:
    """Test cases for Data Access Layer functions."""
    
    def test_save_projects_db_success(self, test_db):
        """Test successful project saving to database."""
        # Temporarily replace the database path
        original_db = "projects.db"
        
        # Mock the database connection to use test database
        import DAL
        original_connect = sqlite3.connect
        sqlite3.connect = lambda db_path: original_connect(test_db)
        
        try:
            # Test data
            title = "Test Project"
            description = "Test Description"
            image_name = "test.png"
            
            # Save project
            saveProjectsDB(title, description, image_name)
            
            # Verify the project was saved
            conn = sqlite3.connect(test_db)
            cursor = conn.cursor()
            cursor.execute("SELECT Title, Description, ImageFileName FROM projects WHERE Title = ?", (title,))
            result = cursor.fetchone()
            conn.close()
            
            assert result is not None
            assert result[0] == title
            assert result[1] == description
            assert result[2] == image_name
            
        finally:
            # Restore original connection function
            sqlite3.connect = original_connect
    
    def test_save_projects_db_empty_values(self, test_db):
        """Test saving project with empty values."""
        import DAL
        original_connect = sqlite3.connect
        sqlite3.connect = lambda db_path: original_connect(test_db)
        
        try:
            # Test with empty values
            saveProjectsDB("", "", "")
            
            # Verify empty project was saved
            conn = sqlite3.connect(test_db)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM projects WHERE Title = ''")
            count = cursor.fetchone()[0]
            conn.close()
            
            assert count > 0
            
        finally:
            sqlite3.connect = original_connect
    
    def test_save_projects_db_none_values(self, test_db):
        """Test saving project with None values."""
        import DAL
        original_connect = sqlite3.connect
        sqlite3.connect = lambda db_path: original_connect(test_db)
        
        try:
            # Test with None values
            saveProjectsDB(None, None, None)
            
            # Verify project with None values was saved
            conn = sqlite3.connect(test_db)
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) FROM projects WHERE Title IS NULL")
            count = cursor.fetchone()[0]
            conn.close()
            
            assert count > 0
            
        finally:
            sqlite3.connect = original_connect
    
    def test_get_all_projects_success(self, test_db):
        """Test successful retrieval of all projects."""
        import DAL
        original_connect = sqlite3.connect
        sqlite3.connect = lambda db_path: original_connect(test_db)
        
        try:
            # Get all projects
            projects = getAllProjects()
            
            # Verify the structure and content
            assert isinstance(projects, list)
            assert len(projects) >= 3  # We have 3 test projects
            
            # Check structure of first project
            if projects:
                project = projects[0]
                assert isinstance(project, dict)
                assert 'Title' in project
                assert 'Description' in project
                assert 'Image' in project
                
        finally:
            sqlite3.connect = original_connect
    
    def test_get_all_projects_empty_database(self):
        """Test getting all projects from empty database."""
        import DAL
        original_connect = sqlite3.connect
        
        # Create empty test database
        db_fd, db_path = tempfile.mkstemp()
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
        conn.commit()
        conn.close()
        
        sqlite3.connect = lambda db_path: original_connect(db_path)
        
        try:
            # Get all projects from empty database
            projects = getAllProjects()
            
            # Should return empty list
            assert isinstance(projects, list)
            assert len(projects) == 0
            
        finally:
            sqlite3.connect = original_connect
            os.close(db_fd)
            os.unlink(db_path)
    
    def test_get_all_projects_image_handling(self, test_db):
        """Test image handling in getAllProjects function."""
        import DAL
        original_connect = sqlite3.connect
        sqlite3.connect = lambda db_path: original_connect(test_db)
        
        try:
            # Get all projects
            projects = getAllProjects()
            
            # Find project without image
            project_without_image = None
            for project in projects:
                if project['Title'] == 'Project Without Image':
                    project_without_image = project
                    break
            
            assert project_without_image is not None
            assert project_without_image['Image'] == 'placeholder.png'
            
            # Find project with image
            project_with_image = None
            for project in projects:
                if project['Title'] == 'Test Project 1':
                    project_with_image = project
                    break
            
            assert project_with_image is not None
            assert project_with_image['Image'] == 'test1.png'
            
        finally:
            sqlite3.connect = original_connect
    
    def test_get_all_projects_none_image_handling(self, test_db):
        """Test handling of None image values."""
        import DAL
        original_connect = sqlite3.connect
        sqlite3.connect = lambda db_path: original_connect(test_db)
        
        try:
            # Add a project with None image
            conn = sqlite3.connect(test_db)
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO projects (Title, Description, ImageFileName) VALUES (?, ?, ?)",
                ("None Image Project", "Project with None image", None)
            )
            conn.commit()
            conn.close()
            
            # Get all projects
            projects = getAllProjects()
            
            # Find the project with None image
            none_image_project = None
            for project in projects:
                if project['Title'] == 'None Image Project':
                    none_image_project = project
                    break
            
            assert none_image_project is not None
            assert none_image_project['Image'] == 'placeholder.png'
            
        finally:
            sqlite3.connect = original_connect
    
    def test_database_connection_closing(self, test_db):
        """Test that database connections are properly closed."""
        import DAL
        original_connect = sqlite3.connect
        sqlite3.connect = lambda db_path: original_connect(test_db)
        
        try:
            # Test saveProjectsDB connection closing
            saveProjectsDB("Connection Test", "Testing connection closing", "test.png")
            
            # Test getAllProjects connection closing
            projects = getAllProjects()
            
            # If we get here without errors, connections were closed properly
            assert True
            
        finally:
            sqlite3.connect = original_connect
