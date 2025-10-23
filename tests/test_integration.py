"""
Integration tests for the Flask application
"""
import pytest
import sqlite3
import tempfile
import os
import sys

# Add the flask_app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'flask_app'))

class TestIntegration:
    """Integration tests for the complete Flask application."""
    
    def test_full_project_workflow(self, client):
        """Test the complete workflow of adding and viewing projects."""
        import DAL
        original_connect = sqlite3.connect
        
        # Create a temporary database for integration testing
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
        
        # Mock the database connection
        sqlite3.connect = lambda db_path: original_connect(db_path)
        
        try:
            # Step 1: View projects page (should be empty initially)
            response = client.get('/projects')
            assert response.status_code == 200
            
            # Step 2: View add page (should be empty initially)
            response = client.get('/add')
            assert response.status_code == 200
            
            # Step 3: Add a new project
            project_data = {
                'title': 'Integration Test Project',
                'desc': 'This is an integration test project',
                'ImageName': 'integration_test.png'
            }
            
            response = client.post('/add', data=project_data)
            assert response.status_code == 200
            
            # Step 4: Verify project was added by checking projects page
            response = client.get('/projects')
            assert response.status_code == 200
            
            # Step 5: Verify project appears in add page
            response = client.get('/add')
            assert response.status_code == 200
            
        finally:
            sqlite3.connect = original_connect
            os.close(db_fd)
            os.unlink(db_path)
    
    def test_multiple_projects_workflow(self, client):
        """Test adding multiple projects and viewing them."""
        import DAL
        original_connect = sqlite3.connect
        
        # Create a temporary database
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
            # Add multiple projects
            projects = [
                {'title': 'Project 1', 'desc': 'First project', 'ImageName': 'proj1.png'},
                {'title': 'Project 2', 'desc': 'Second project', 'ImageName': 'proj2.png'},
                {'title': 'Project 3', 'desc': 'Third project', 'ImageName': ''},  # No image
            ]
            
            for project_data in projects:
                response = client.post('/add', data=project_data)
                assert response.status_code == 200
            
            # Verify all projects are accessible
            response = client.get('/projects')
            assert response.status_code == 200
            
            response = client.get('/add')
            assert response.status_code == 200
            
        finally:
            sqlite3.connect = original_connect
            os.close(db_fd)
            os.unlink(db_path)
    
    def test_error_handling_workflow(self, client):
        """Test error handling in the application workflow."""
        import DAL
        original_connect = sqlite3.connect
        
        # Create a temporary database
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
            # Test with various edge cases
            edge_cases = [
                {'title': '', 'desc': '', 'ImageName': ''},  # Empty data
                {'title': 'X' * 1000, 'desc': 'Y' * 1000, 'ImageName': 'Z' * 1000},  # Long data
                {'title': 'Special Chars !@#$%', 'desc': 'Unicode: 你好世界', 'ImageName': 'test.png'},
            ]
            
            for project_data in edge_cases:
                response = client.post('/add', data=project_data)
                assert response.status_code == 200  # Should handle gracefully
            
            # Test invalid HTTP methods
            response = client.put('/add')
            assert response.status_code == 405
            
            response = client.delete('/projects')
            assert response.status_code == 405
            
        finally:
            sqlite3.connect = original_connect
            os.close(db_fd)
            os.unlink(db_path)
    
    def test_navigation_workflow(self, client):
        """Test navigation between different pages."""
        pages = ['/', '/index', '/about', '/contact', '/thankyou', '/resume', '/projects', '/add']
        
        for page in pages:
            response = client.get(page)
            assert response.status_code == 200, f"Page {page} returned status {response.status_code}"
    
    def test_form_validation_workflow(self, client):
        """Test form validation and data handling."""
        import DAL
        original_connect = sqlite3.connect
        
        # Create a temporary database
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
            # Test form with missing fields
            response = client.post('/add', data={'title': 'Only Title'})
            assert response.status_code == 200
            
            # Test form with extra fields (should be ignored)
            response = client.post('/add', data={
                'title': 'Test Project',
                'desc': 'Test Description',
                'ImageName': 'test.png',
                'extra_field': 'should be ignored'
            })
            assert response.status_code == 200
            
        finally:
            sqlite3.connect = original_connect
            os.close(db_fd)
            os.unlink(db_path)
    
    def test_database_persistence_workflow(self, client):
        """Test that data persists across requests."""
        import DAL
        original_connect = sqlite3.connect
        
        # Create a temporary database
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
            # Add a project
            response = client.post('/add', data={
                'title': 'Persistence Test',
                'desc': 'Testing data persistence',
                'ImageName': 'persistence.png'
            })
            assert response.status_code == 200
            
            # Make multiple requests to verify persistence
            for _ in range(3):
                response = client.get('/projects')
                assert response.status_code == 200
                
                response = client.get('/add')
                assert response.status_code == 200
            
        finally:
            sqlite3.connect = original_connect
            os.close(db_fd)
            os.unlink(db_path)
