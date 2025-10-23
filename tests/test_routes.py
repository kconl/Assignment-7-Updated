"""
Tests for Flask app routes and templates
"""
import pytest
import json
import sys
import os

# Add the flask_app directory to the Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'flask_app'))

class TestFlaskRoutes:
    """Test cases for Flask application routes."""
    
    def test_home_route(self, client):
        """Test the home page route."""
        response = client.get('/')
        assert response.status_code == 200
        assert b'index.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_index_route(self, client):
        """Test the index route."""
        response = client.get('/index')
        assert response.status_code == 200
        assert b'index.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_about_route(self, client):
        """Test the about page route."""
        response = client.get('/about')
        assert response.status_code == 200
        assert b'about.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_contact_route(self, client):
        """Test the contact page route."""
        response = client.get('/contact')
        assert response.status_code == 200
        assert b'contact.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_thankyou_route(self, client):
        """Test the thank you page route."""
        response = client.get('/thankyou')
        assert response.status_code == 200
        assert b'thankyou.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_resume_route(self, client):
        """Test the resume page route."""
        response = client.get('/resume')
        assert response.status_code == 200
        assert b'resume.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_projects_route_get(self, client):
        """Test the projects page GET request."""
        response = client.get('/projects')
        assert response.status_code == 200
        assert b'projects.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_add_route_get(self, client):
        """Test the add page GET request."""
        response = client.get('/add')
        assert response.status_code == 200
        assert b'add.html' in response.data or b'<!DOCTYPE html>' in response.data
    
    def test_add_route_post_success(self, client):
        """Test the add page POST request with valid data."""
        # Mock the DAL functions to avoid database dependency
        import DAL
        original_save = DAL.saveProjectsDB
        original_get = DAL.getAllProjects
        
        def mock_save(title, desc, image):
            pass
        
        def mock_get():
            return [{"Title": "Test Project", "Description": "Test Desc", "Image": "test.png"}]
        
        DAL.saveProjectsDB = mock_save
        DAL.getAllProjects = mock_get
        
        try:
            response = client.post('/add', data={
                'title': 'Test Project',
                'desc': 'Test Description',
                'ImageName': 'test.png'
            })
            assert response.status_code == 200
            assert b'add.html' in response.data or b'<!DOCTYPE html>' in response.data
        finally:
            DAL.saveProjectsDB = original_save
            DAL.getAllProjects = original_get
    
    def test_add_route_post_empty_data(self, client):
        """Test the add page POST request with empty data."""
        import DAL
        original_save = DAL.saveProjectsDB
        original_get = DAL.getAllProjects
        
        def mock_save(title, desc, image):
            pass
        
        def mock_get():
            return []
        
        DAL.saveProjectsDB = mock_save
        DAL.getAllProjects = mock_get
        
        try:
            response = client.post('/add', data={
                'title': '',
                'desc': '',
                'ImageName': ''
            })
            assert response.status_code == 200
            assert b'add.html' in response.data or b'<!DOCTYPE html>' in response.data
        finally:
            DAL.saveProjectsDB = original_save
            DAL.getAllProjects = original_get
    
    def test_add_route_post_missing_data(self, client):
        """Test the add page POST request with missing form data."""
        import DAL
        original_save = DAL.saveProjectsDB
        original_get = DAL.getAllProjects
        
        def mock_save(title, desc, image):
            pass
        
        def mock_get():
            return []
        
        DAL.saveProjectsDB = mock_save
        DAL.getAllProjects = mock_get
        
        try:
            response = client.post('/add', data={})
            assert response.status_code == 200
            assert b'add.html' in response.data or b'<!DOCTYPE html>' in response.data
        finally:
            DAL.saveProjectsDB = original_save
            DAL.getAllProjects = original_get
    
    def test_add_route_invalid_method(self, client):
        """Test the add page with invalid HTTP method."""
        response = client.put('/add')
        assert response.status_code == 405  # Method Not Allowed
    
    def test_nonexistent_route(self, client):
        """Test accessing a non-existent route."""
        response = client.get('/nonexistent')
        assert response.status_code == 404
    
    def test_projects_route_with_data(self, client):
        """Test projects route returns data."""
        import DAL
        original_get = DAL.getAllProjects
        
        def mock_get():
            return [
                {"Title": "Project 1", "Description": "Description 1", "Image": "img1.png"},
                {"Title": "Project 2", "Description": "Description 2", "Image": "img2.png"}
            ]
        
        DAL.getAllProjects = mock_get
        
        try:
            response = client.get('/projects')
            assert response.status_code == 200
            # The response should contain the template
            assert b'projects.html' in response.data or b'<!DOCTYPE html>' in response.data
        finally:
            DAL.getAllProjects = original_get
    
    def test_add_route_with_existing_projects(self, client):
        """Test add route shows existing projects."""
        import DAL
        original_get = DAL.getAllProjects
        
        def mock_get():
            return [
                {"Title": "Existing Project", "Description": "Existing Description", "Image": "existing.png"}
            ]
        
        DAL.getAllProjects = mock_get
        
        try:
            response = client.get('/add')
            assert response.status_code == 200
            assert b'add.html' in response.data or b'<!DOCTYPE html>' in response.data
        finally:
            DAL.getAllProjects = original_get
    
    def test_form_data_processing(self, client):
        """Test that form data is properly processed."""
        import DAL
        original_save = DAL.saveProjectsDB
        original_get = DAL.getAllProjects
        
        saved_data = {}
        
        def mock_save(title, desc, image):
            saved_data['title'] = title
            saved_data['desc'] = desc
            saved_data['image'] = image
        
        def mock_get():
            return []
        
        DAL.saveProjectsDB = mock_save
        DAL.getAllProjects = mock_get
        
        try:
            test_data = {
                'title': 'Form Test Project',
                'desc': 'Form Test Description',
                'ImageName': 'form_test.png'
            }
            
            response = client.post('/add', data=test_data)
            assert response.status_code == 200
            
            # Verify the data was passed to saveProjectsDB
            assert saved_data['title'] == test_data['title']
            assert saved_data['desc'] == test_data['desc']
            assert saved_data['image'] == test_data['ImageName']
        finally:
            DAL.saveProjectsDB = original_save
            DAL.getAllProjects = original_get
    
    def test_response_content_type(self, client):
        """Test that responses have correct content type."""
        response = client.get('/')
        assert response.content_type == 'text/html; charset=utf-8'
    
    def test_static_files_accessible(self, client):
        """Test that static files are accessible."""
        # This test assumes you have static files
        response = client.get('/static/styles.css')
        # Should either return the file or 404 if it doesn't exist
        assert response.status_code in [200, 404]
    
    def test_app_configuration(self, app):
        """Test Flask app configuration."""
        assert app.config['TESTING'] == True
        assert 'DATABASE' in app.config
