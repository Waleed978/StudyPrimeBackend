import requests
import json

# Test the course search API with multiple values
base_url = "http://localhost:8000/api/v1/course-search"

def test_multiple_values():
    """Test the course search API with multiple values for the same parameter"""
    
    print("=== Testing Multiple Values for Same Parameter ===\n")
    
    # Test 1: Multiple countries
    print("1. Testing multiple countries...")
    response = requests.get(f"{base_url}/search?country=UK&country=USA&country=Canada")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
        print(f"Filters applied: {data.get('filters_applied', {})}")
    print("-" * 50)
    
    # Test 2: Multiple universities
    print("2. Testing multiple universities...")
    response = requests.get(f"{base_url}/search?university_name=Oxford&university_name=Cambridge&university_name=Harvard")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 3: Multiple course names
    print("3. Testing multiple course names...")
    response = requests.get(f"{base_url}/search?course_name=Computer Science&course_name=Engineering&course_name=Business")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 4: Multiple intakes
    print("4. Testing multiple intakes...")
    response = requests.get(f"{base_url}/search?intake=Fall&intake=Spring&intake=Summer")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 5: Multiple assessment modes
    print("5. Testing multiple assessment modes...")
    response = requests.get(f"{base_url}/search?assessment_mode=Written Exam&assessment_mode=Project&assessment_mode=Interview")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 6: Multiple language tests
    print("6. Testing multiple language tests...")
    response = requests.get(f"{base_url}/search?test_names=IELTS&test_names=TOEFL&test_names=PTE")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)
    
    # Test 7: Complex combination with multiple values
    print("7. Testing complex combination with multiple values...")
    response = requests.get(
        f"{base_url}/search?"
        "country=UK&country=USA&"
        "university_name=Oxford&university_name=Cambridge&"
        "course_name=Computer Science&course_name=Engineering&"
        "max_fee_year=30000&"
        "limit=10"
    )
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
        print(f"Filters applied: {data.get('filters_applied', {})}")
    print("-" * 50)
    
    # Test 8: Multiple locations and states
    print("8. Testing multiple locations and states...")
    response = requests.get(
        f"{base_url}/search?"
        "location=London&location=Manchester&"
        "state=England&state=Scotland&"
        "limit=5"
    )
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
    print("-" * 50)

def test_url_examples():
    """Show example URLs for different multiple value scenarios"""
    
    print("\n=== Example URLs for Multiple Values ===\n")
    
    examples = [
        {
            "description": "Multiple Countries",
            "url": "/api/v1/course-search/search?country=UK&country=USA&country=Canada"
        },
        {
            "description": "Multiple Universities",
            "url": "/api/v1/course-search/search?university_name=Oxford&university_name=Cambridge&university_name=Harvard"
        },
        {
            "description": "Multiple Course Names",
            "url": "/api/v1/course-search/search?course_name=Computer Science&course_name=Engineering&course_name=Business"
        },
        {
            "description": "Multiple Intakes",
            "url": "/api/v1/course-search/search?intake=Fall&intake=Spring&intake=Summer"
        },
        {
            "description": "Multiple Assessment Modes",
            "url": "/api/v1/course-search/search?assessment_mode=Written Exam&assessment_mode=Project&assessment_mode=Interview"
        },
        {
            "description": "Multiple Language Tests",
            "url": "/api/v1/course-search/search?test_names=IELTS&test_names=TOEFL&test_names=PTE"
        },
        {
            "description": "Complex Combination",
            "url": "/api/v1/course-search/search?country=UK&country=USA&university_name=Oxford&course_name=Computer Science&max_fee_year=30000"
        }
    ]
    
    for i, example in enumerate(examples, 1):
        print(f"{i}. {example['description']}")
        print(f"   {example['url']}")
        print()

if __name__ == "__main__":
    test_multiple_values()
    test_url_examples() 