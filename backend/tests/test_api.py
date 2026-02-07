import requests
import uuid
from pprint import pprint

# Base URL for the API
BASE_URL = "http://localhost:8000"

# Sample user_id for testing (using a random UUID)
TEST_USER_ID = str(uuid.uuid4())


def test_create_task():
    """Test creating a new task"""
    url = f"{BASE_URL}/api/tasks/"
    payload = {
        "title": "Test Task",
        "description": "This is a test task",
        "completed": False
    }
    
    response = requests.post(url, json=payload, params={"user_id": TEST_USER_ID})
    print(f"CREATE TASK - Status Code: {response.status_code}")
    print(f"Response: {response.json()}")
    return response.json().get('data', {}).get('id')


def test_get_tasks():
    """Test getting all tasks for a user"""
    url = f"{BASE_URL}/api/tasks/"
    
    response = requests.get(url, params={"user_id": TEST_USER_ID})
    print(f"\nGET TASKS - Status Code: {response.status_code}")
    print(f"Response: {response.json()}")


def test_get_single_task(task_id):
    """Test getting a single task"""
    if not task_id:
        print("\nGET SINGLE TASK - Skipped (no task_id)")
        return
        
    url = f"{BASE_URL}/api/tasks/{task_id}"
    
    response = requests.get(url, params={"user_id": TEST_USER_ID})
    print(f"\nGET SINGLE TASK - Status Code: {response.status_code}")
    print(f"Response: {response.json()}")


def test_update_task(task_id):
    """Test updating a task"""
    if not task_id:
        print("\nUPDATE TASK - Skipped (no task_id)")
        return
        
    url = f"{BASE_URL}/api/tasks/{task_id}"
    payload = {
        "title": "Updated Test Task",
        "description": "This is an updated test task"
    }
    
    response = requests.put(url, json=payload, params={"user_id": TEST_USER_ID})
    print(f"\nUPDATE TASK - Status Code: {response.status_code}")
    print(f"Response: {response.json()}")


def test_toggle_task_completion(task_id):
    """Test toggling task completion status"""
    if not task_id:
        print("\nTOGGLE TASK COMPLETION - Skipped (no task_id)")
        return
        
    url = f"{BASE_URL}/api/tasks/{task_id}/toggle"
    
    response = requests.patch(url, params={"user_id": TEST_USER_ID})
    print(f"\nTOGGLE TASK COMPLETION - Status Code: {response.status_code}")
    print(f"Response: {response.json()}")


def test_delete_task(task_id):
    """Test deleting a task"""
    if not task_id:
        print("\nDELETE TASK - Skipped (no task_id)")
        return
        
    url = f"{BASE_URL}/api/tasks/{task_id}"
    
    response = requests.delete(url, params={"user_id": TEST_USER_ID})
    print(f"\nDELETE TASK - Status Code: {response.status_code}")
    print(f"Response: {response.json()}")


def run_tests():
    """Run all tests in sequence"""
    print("Starting API tests...\n")
    
    # Create a task
    task_id = test_create_task()
    
    # Get all tasks
    test_get_tasks()
    
    # Get single task
    test_get_single_task(task_id)
    
    # Update task
    test_update_task(task_id)
    
    # Toggle task completion
    test_toggle_task_completion(task_id)
    
    # Get single task again to see changes
    test_get_single_task(task_id)
    
    # Delete task
    test_delete_task(task_id)
    
    # Get tasks again to confirm deletion
    test_get_tasks()
    
    print("\nAPI tests completed!")


if __name__ == "__main__":
    run_tests()