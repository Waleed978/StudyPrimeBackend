import requests
import json

# Test the course search API
base_url = "http://localhost:8000/api/v1/course-search"

def test_course_search():
    """Test the course search API with various filters"""
    
    # Test 1: Search without any filters
    print("Testing course search without filters...")
    response = requests.get(f"{base_url}/search")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
        print(f"Filters applied: {data.get('filters_applied', {})}")
        if data.get('courses'):
            print(f"First course: {data['courses'][0]}")
    print("-" * 50)
    
    # Test 2: Search with course name filter
    print("Testing course search with course name filter...")
    response = requests.get(f"{base_url}/search?course_name=Computer Science")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 3: Search with university name filter
    print("Testing course search with university name filter...")
    response = requests.get(f"{base_url}/search?university_name=University of Oxford")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 4: Search with country filter
    print("Testing course search with country filter...")
    response = requests.get(f"{base_url}/search?country=UK")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 5: Search with multiple filters
    print("Testing course search with multiple filters...")
    response = requests.get(f"{base_url}/search?country=UK&max_fee_year=25000&limit=5")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
        print(f"Filters applied: {data.get('filters_applied', {})}")
    print("-" * 50)

if __name__ == "__main__":
    test_course_search() 