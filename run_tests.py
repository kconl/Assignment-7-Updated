#!/usr/bin/env python3
"""
Test runner script for Flask personal website
Run this script to execute all tests
"""

import subprocess
import sys
import os

def run_tests():
    """Run all pytest tests with coverage."""
    print("Running Flask Personal Website Tests...")
    print("=" * 50)
    
    # Change to the project directory
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    
    # Run pytest with coverage
    cmd = [
        sys.executable, '-m', 'pytest',
        'tests/',
        '--verbose',
        '--cov=flask_app',
        '--cov-report=html',
        '--cov-report=term-missing',
        '--tb=short'
    ]
    
    try:
        result = subprocess.run(cmd, check=True)
        print("\n" + "=" * 50)
        print("All tests passed! ✅")
        print("Coverage report generated in htmlcov/index.html")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\nTests failed with exit code {e.returncode} ❌")
        return False

def run_specific_test(test_file):
    """Run a specific test file."""
    print(f"Running {test_file}...")
    print("=" * 50)
    
    project_dir = os.path.dirname(os.path.abspath(__file__))
    os.chdir(project_dir)
    
    cmd = [sys.executable, '-m', 'pytest', f'tests/{test_file}', '--verbose', '--tb=short']
    
    try:
        subprocess.run(cmd, check=True)
        print(f"\n{test_file} tests passed! ✅")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n{test_file} tests failed ❌")
        return False

if __name__ == '__main__':
    if len(sys.argv) > 1:
        # Run specific test file
        test_file = sys.argv[1]
        success = run_specific_test(test_file)
    else:
        # Run all tests
        success = run_tests()
    
    sys.exit(0 if success else 1)
