import requests
import json

# Test the course search API to verify first year tuition fee
base_url = "http://localhost:8000/api/v1/course-search"

def test_tuition_fee_in_response():
    """Test that first_year_tuition_fee is included in the response"""
    
    print("=== Testing First Year Tuition Fee in Response ===\n")
    
    # Test 1: Basic search to check tuition fee field
    print("1. Testing basic search for tuition fee field...")
    response = requests.get(f"{base_url}/search?limit=5")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
        
        if data.get('courses'):
            first_course = data['courses'][0]
            print(f"First course structure:")
            for key, value in first_course.items():
                print(f"  {key}: {value}")
            
            # Check if first_year_tuition_fee exists
            if 'first_year_tuition_fee' in first_course:
                print(f"\n✅ First year tuition fee found: {first_course['first_year_tuition_fee']}")
            else:
                print(f"\n❌ First year tuition fee NOT found in response")
        else:
            print("No courses found in response")
    print("-" * 50)
    
    # Test 2: Search with fee filter
    print("2. Testing search with max fee filter...")
    response = requests.get(f"{base_url}/search?max_fee_year=30000&limit=3")
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
        
        if data.get('courses'):
            for i, course in enumerate(data['courses'][:3], 1):
                print(f"Course {i}:")
                print(f"  University: {course.get('university_name', 'N/A')}")
                print(f"  Course: {course.get('course_name', 'N/A')}")
                print(f"  First Year Tuition Fee: {course.get('first_year_tuition_fee', 'N/A')}")
                print(f"  Deposit: {course.get('deposit_amount', 'N/A')}")
                print()
    print("-" * 50)
    
    # Test 3: Search with multiple filters including fee
    print("3. Testing complex search with fee information...")
    response = requests.get(
        f"{base_url}/search?"
        "country=UK&"
        "max_fee_year=25000&"
        "limit=2"
    )
    print(f"Status: {response.status_code}")
    if response.status_code == 200:
        data = response.json()
        print(f"Total courses found: {data.get('total_count', 0)}")
        print(f"Filters applied: {data.get('filters_applied', {})}")
        
        if data.get('courses'):
            for i, course in enumerate(data['courses'], 1):
                print(f"Course {i} Details:")
                print(f"  University: {course.get('university_name', 'N/A')}")
                print(f"  Course: {course.get('course_name', 'N/A')}")
                print(f"  Location: {course.get('location', 'N/A')}, {course.get('country', 'N/A')}")
                print(f"  First Year Tuition Fee: £{course.get('first_year_tuition_fee', 'N/A')}")
                print(f"  Deposit Amount: £{course.get('deposit_amount', 'N/A')}")
                print(f"  Intake: {course.get('intake', 'N/A')} {course.get('year', 'N/A')}")
                print()

def test_fee_filtering():
    """Test that fee filtering works correctly"""
    
    print("\n=== Testing Fee Filtering ===\n")
    
    # Test different fee ranges
    fee_ranges = [
        (10000, "Low fee courses (≤£10,000)"),
        (20000, "Medium fee courses (≤£20,000)"),
        (30000, "High fee courses (≤£30,000)")
    ]
    
    for max_fee, description in fee_ranges:
        print(f"Testing {description}...")
        response = requests.get(f"{base_url}/search?max_fee_year={max_fee}&limit=3")
        
        if response.status_code == 200:
            data = response.json()
            print(f"  Found {data.get('total_count', 0)} courses")
            
            if data.get('courses'):
                for course in data['courses']:
                    fee = course.get('first_year_tuition_fee', 0)
                    print(f"    - {course.get('course_name', 'N/A')}: £{fee}")
            print()
        else:
            print(f"  Error: {response.status_code}")

if __name__ == "__main__":
    test_tuition_fee_in_response()
    test_fee_filtering() 