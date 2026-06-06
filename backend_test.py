#!/usr/bin/env python3
"""
Comprehensive Backend API Tests for Jiir's Family Construction Website
Tests all contact form and quote request endpoints with various scenarios
"""

import requests
import json
from datetime import datetime

# Backend URL from frontend/.env
BASE_URL = "https://jiir-infrastructure.preview.emergentagent.com/api"

# Color codes for output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
BLUE = '\033[94m'
RESET = '\033[0m'

test_results = {
    "passed": 0,
    "failed": 0,
    "errors": []
}


def print_test_header(test_name):
    """Print formatted test header"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}TEST: {test_name}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")


def print_result(passed, message, details=None):
    """Print test result with color coding"""
    global test_results
    
    if passed:
        print(f"{GREEN}✓ PASS:{RESET} {message}")
        test_results["passed"] += 1
    else:
        print(f"{RED}✗ FAIL:{RESET} {message}")
        test_results["failed"] += 1
        error_info = {"message": message}
        if details:
            error_info["details"] = details
            print(f"{RED}  Details: {details}{RESET}")
        test_results["errors"].append(error_info)


def print_summary():
    """Print final test summary"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}TEST SUMMARY{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    print(f"Total Tests: {test_results['passed'] + test_results['failed']}")
    print(f"{GREEN}Passed: {test_results['passed']}{RESET}")
    print(f"{RED}Failed: {test_results['failed']}{RESET}")
    
    if test_results["errors"]:
        print(f"\n{RED}FAILED TESTS:{RESET}")
        for i, error in enumerate(test_results["errors"], 1):
            print(f"{i}. {error['message']}")
            if "details" in error:
                print(f"   {error['details']}")


# ============================================================================
# CONTACT FORM API TESTS (POST /api/contact)
# ============================================================================

def test_contact_valid_all_fields():
    """Test contact form with all fields including optional phone"""
    print_test_header("Contact Form - Valid submission with all fields")
    
    payload = {
        "name": "John Smith",
        "email": "john.smith@example.com",
        "phone": "+1-555-0123",
        "message": "I'm interested in learning more about your residential construction services."
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success") and "data" in data and "id" in data["data"]:
                print_result(True, "Valid contact submission with all fields accepted")
                print(f"  Response: {json.dumps(data, indent=2)}")
            else:
                print_result(False, "Response format incorrect", f"Expected success=true and data.id, got: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_contact_valid_without_phone():
    """Test contact form without optional phone field"""
    print_test_header("Contact Form - Valid submission without optional phone")
    
    payload = {
        "name": "Sarah Johnson",
        "email": "sarah.j@example.com",
        "message": "Can you provide a quote for commercial building renovation?"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success") and "data" in data and "id" in data["data"]:
                print_result(True, "Valid contact submission without phone accepted")
            else:
                print_result(False, "Response format incorrect", f"Got: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_contact_invalid_email():
    """Test contact form with invalid email format"""
    print_test_header("Contact Form - Invalid email format")
    
    payload = {
        "name": "Test User",
        "email": "not-an-email",
        "message": "This should fail validation"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        # Should return 422 for validation error
        if response.status_code == 422:
            print_result(True, "Invalid email correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Invalid email rejected (returned 200 with success=false)")
            else:
                print_result(False, "Invalid email was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_contact_missing_name():
    """Test contact form with missing required name field"""
    print_test_header("Contact Form - Missing required name field")
    
    payload = {
        "email": "test@example.com",
        "message": "Missing name field"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 422:
            print_result(True, "Missing name field correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Missing name rejected (returned 200 with success=false)")
            else:
                print_result(False, "Missing name was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_contact_missing_email():
    """Test contact form with missing required email field"""
    print_test_header("Contact Form - Missing required email field")
    
    payload = {
        "name": "Test User",
        "message": "Missing email field"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 422:
            print_result(True, "Missing email field correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Missing email rejected (returned 200 with success=false)")
            else:
                print_result(False, "Missing email was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_contact_missing_message():
    """Test contact form with missing required message field"""
    print_test_header("Contact Form - Missing required message field")
    
    payload = {
        "name": "Test User",
        "email": "test@example.com"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 422:
            print_result(True, "Missing message field correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Missing message rejected (returned 200 with success=false)")
            else:
                print_result(False, "Missing message was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_contact_very_long_message():
    """Test contact form with very long message (edge case)"""
    print_test_header("Contact Form - Very long message (edge case)")
    
    # Create a message close to the 2000 character limit
    long_message = "A" * 1900 + " This is a very long message to test the edge case handling."
    
    payload = {
        "name": "Edge Case Tester",
        "email": "edge@example.com",
        "message": long_message
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print_result(True, f"Long message ({len(long_message)} chars) accepted")
            else:
                print_result(False, "Long message rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_contact_exceeds_max_length():
    """Test contact form with message exceeding max length"""
    print_test_header("Contact Form - Message exceeding max length (2000 chars)")
    
    # Create a message exceeding the 2000 character limit
    too_long_message = "A" * 2100
    
    payload = {
        "name": "Edge Case Tester",
        "email": "edge@example.com",
        "message": too_long_message
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 422:
            print_result(True, "Message exceeding max length correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Message exceeding max length rejected")
            else:
                print_result(False, "Message exceeding max length was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


# ============================================================================
# QUOTE REQUEST API TESTS (POST /api/quote)
# ============================================================================

def test_quote_valid_all_fields():
    """Test quote request with all fields"""
    print_test_header("Quote Request - Valid submission with all fields")
    
    payload = {
        "name": "Michael Brown",
        "email": "michael.brown@example.com",
        "phone": "+1-555-9876",
        "project_type": "residential",
        "budget": "$100,000 - $250,000",
        "timeline": "3-6 months",
        "description": "Looking to build a 3-bedroom family home with modern amenities and energy-efficient features."
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success") and "data" in data and "id" in data["data"]:
                print_result(True, "Valid quote request with all fields accepted")
                print(f"  Response: {json.dumps(data, indent=2)}")
            else:
                print_result(False, "Response format incorrect", f"Expected success=true and data.id, got: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_valid_without_optional_fields():
    """Test quote request without optional budget and timeline"""
    print_test_header("Quote Request - Valid submission without optional fields")
    
    payload = {
        "name": "Emily Davis",
        "email": "emily.d@example.com",
        "phone": "+1-555-4567",
        "project_type": "commercial",
        "description": "Need to renovate an office building with approximately 5000 sq ft of space."
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success") and "data" in data and "id" in data["data"]:
                print_result(True, "Valid quote request without optional fields accepted")
            else:
                print_result(False, "Response format incorrect", f"Got: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_invalid_email():
    """Test quote request with invalid email format"""
    print_test_header("Quote Request - Invalid email format")
    
    payload = {
        "name": "Test User",
        "email": "invalid-email-format",
        "phone": "+1-555-0000",
        "project_type": "residential",
        "description": "This should fail validation"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 422:
            print_result(True, "Invalid email correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Invalid email rejected (returned 200 with success=false)")
            else:
                print_result(False, "Invalid email was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_missing_required_fields():
    """Test quote request with missing required fields"""
    print_test_header("Quote Request - Missing required fields")
    
    # Missing phone, project_type, and description
    payload = {
        "name": "Incomplete User",
        "email": "incomplete@example.com"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 422:
            print_result(True, "Missing required fields correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Missing required fields rejected")
            else:
                print_result(False, "Missing required fields was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_project_type_residential():
    """Test quote request with project_type: residential"""
    print_test_header("Quote Request - Project type: residential")
    
    payload = {
        "name": "Residential Client",
        "email": "residential@example.com",
        "phone": "+1-555-1111",
        "project_type": "residential",
        "description": "Building a new residential home"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print_result(True, "Project type 'residential' accepted")
            else:
                print_result(False, "Project type 'residential' rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_project_type_commercial():
    """Test quote request with project_type: commercial"""
    print_test_header("Quote Request - Project type: commercial")
    
    payload = {
        "name": "Commercial Client",
        "email": "commercial@example.com",
        "phone": "+1-555-2222",
        "project_type": "commercial",
        "description": "Building a new commercial office space"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print_result(True, "Project type 'commercial' accepted")
            else:
                print_result(False, "Project type 'commercial' rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_project_type_renovation():
    """Test quote request with project_type: renovation"""
    print_test_header("Quote Request - Project type: renovation")
    
    payload = {
        "name": "Renovation Client",
        "email": "renovation@example.com",
        "phone": "+1-555-3333",
        "project_type": "renovation",
        "description": "Renovating an existing building"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print_result(True, "Project type 'renovation' accepted")
            else:
                print_result(False, "Project type 'renovation' rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_project_type_other():
    """Test quote request with project_type: other"""
    print_test_header("Quote Request - Project type: other")
    
    payload = {
        "name": "Other Client",
        "email": "other@example.com",
        "phone": "+1-555-4444",
        "project_type": "other",
        "description": "Custom construction project"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print_result(True, "Project type 'other' accepted")
            else:
                print_result(False, "Project type 'other' rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_very_long_description():
    """Test quote request with very long description (edge case)"""
    print_test_header("Quote Request - Very long description (edge case)")
    
    # Create a description close to the 2000 character limit
    long_description = "B" * 1900 + " This is a very long description to test edge case handling."
    
    payload = {
        "name": "Edge Case Tester",
        "email": "edge.quote@example.com",
        "phone": "+1-555-5555",
        "project_type": "residential",
        "description": long_description
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                print_result(True, f"Long description ({len(long_description)} chars) accepted")
            else:
                print_result(False, "Long description rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_quote_exceeds_max_length():
    """Test quote request with description exceeding max length"""
    print_test_header("Quote Request - Description exceeding max length (2000 chars)")
    
    # Create a description exceeding the 2000 character limit
    too_long_description = "B" * 2100
    
    payload = {
        "name": "Edge Case Tester",
        "email": "edge.quote@example.com",
        "phone": "+1-555-5555",
        "project_type": "residential",
        "description": too_long_description
    }
    
    try:
        response = requests.post(f"{BASE_URL}/quote", json=payload, timeout=10)
        
        if response.status_code == 422:
            print_result(True, "Description exceeding max length correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Description exceeding max length rejected")
            else:
                print_result(False, "Description exceeding max length was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


# ============================================================================
# GET ENDPOINTS TESTS
# ============================================================================

def test_get_contact_submissions():
    """Test GET /api/contact endpoint"""
    print_test_header("GET Contact Submissions - Retrieve all submissions")
    
    try:
        response = requests.get(f"{BASE_URL}/contact", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success") and "data" in data:
                submissions = data["data"]
                print_result(True, f"Successfully retrieved {len(submissions)} contact submissions")
                
                # Check if sorted by created_at descending
                if len(submissions) > 1:
                    dates = [s.get("created_at") for s in submissions if s.get("created_at")]
                    if dates == sorted(dates, reverse=True):
                        print(f"  {GREEN}✓{RESET} Submissions correctly sorted by created_at (descending)")
                    else:
                        print(f"  {YELLOW}⚠{RESET} Submissions may not be sorted correctly")
                
                # Verify datetime fields are properly serialized
                if submissions:
                    first_submission = submissions[0]
                    if "created_at" in first_submission:
                        print(f"  {GREEN}✓{RESET} Datetime field 'created_at' present: {first_submission['created_at']}")
                    else:
                        print(f"  {YELLOW}⚠{RESET} Datetime field 'created_at' missing")
            else:
                print_result(False, "Response format incorrect", f"Expected success=true and data array, got: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_get_quote_requests():
    """Test GET /api/quote endpoint"""
    print_test_header("GET Quote Requests - Retrieve all quote requests")
    
    try:
        response = requests.get(f"{BASE_URL}/quote", timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success") and "data" in data:
                quotes = data["data"]
                print_result(True, f"Successfully retrieved {len(quotes)} quote requests")
                
                # Check if sorted by created_at descending
                if len(quotes) > 1:
                    dates = [q.get("created_at") for q in quotes if q.get("created_at")]
                    if dates == sorted(dates, reverse=True):
                        print(f"  {GREEN}✓{RESET} Quote requests correctly sorted by created_at (descending)")
                    else:
                        print(f"  {YELLOW}⚠{RESET} Quote requests may not be sorted correctly")
                
                # Verify datetime fields are properly serialized
                if quotes:
                    first_quote = quotes[0]
                    if "created_at" in first_quote:
                        print(f"  {GREEN}✓{RESET} Datetime field 'created_at' present: {first_quote['created_at']}")
                    else:
                        print(f"  {YELLOW}⚠{RESET} Datetime field 'created_at' missing")
            else:
                print_result(False, "Response format incorrect", f"Expected success=true and data array, got: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


# ============================================================================
# ERROR HANDLING TESTS
# ============================================================================

def test_malformed_json_contact():
    """Test contact endpoint with malformed JSON"""
    print_test_header("Error Handling - Malformed JSON (contact)")
    
    try:
        # Send malformed JSON
        response = requests.post(
            f"{BASE_URL}/contact",
            data="{'this is': 'not valid json'",
            headers={"Content-Type": "application/json"},
            timeout=10
        )
        
        # Should return 422 or 400 for malformed JSON
        if response.status_code in [400, 422]:
            print_result(True, f"Malformed JSON correctly rejected with {response.status_code}")
        else:
            print_result(False, f"Expected status 400 or 422, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_empty_body_contact():
    """Test contact endpoint with empty request body"""
    print_test_header("Error Handling - Empty request body (contact)")
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json={}, timeout=10)
        
        # Should return 422 for missing required fields
        if response.status_code == 422:
            print_result(True, "Empty body correctly rejected with 422")
        elif response.status_code == 200:
            data = response.json()
            if not data.get("success"):
                print_result(True, "Empty body rejected (returned 200 with success=false)")
            else:
                print_result(False, "Empty body was accepted", f"Response: {data}")
        else:
            print_result(False, f"Unexpected status code {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_xss_attempt_contact():
    """Test contact endpoint with XSS attempt in text fields"""
    print_test_header("Error Handling - XSS attempt in text fields")
    
    payload = {
        "name": "<script>alert('XSS')</script>",
        "email": "xss@example.com",
        "message": "<img src=x onerror=alert('XSS')>"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                # XSS content should be stored as-is (sanitization should happen on output)
                print_result(True, "XSS content accepted (sanitization should happen on output)")
                print(f"  {YELLOW}Note: Ensure XSS sanitization is implemented on frontend display{RESET}")
            else:
                print_result(False, "XSS content rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


def test_sql_injection_attempt():
    """Test with SQL injection patterns (MongoDB should be safe)"""
    print_test_header("Error Handling - SQL injection patterns")
    
    payload = {
        "name": "'; DROP TABLE users; --",
        "email": "injection@example.com",
        "message": "1' OR '1'='1"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/contact", json=payload, timeout=10)
        
        if response.status_code == 200:
            data = response.json()
            if data.get("success"):
                # MongoDB should handle this safely
                print_result(True, "SQL injection patterns handled safely (MongoDB)")
            else:
                print_result(False, "SQL injection patterns rejected", f"Response: {data}")
        else:
            print_result(False, f"Expected status 200, got {response.status_code}", response.text)
    except Exception as e:
        print_result(False, "Request failed with exception", str(e))


# ============================================================================
# MAIN TEST RUNNER
# ============================================================================

def main():
    """Run all backend tests"""
    print(f"\n{BLUE}{'='*80}{RESET}")
    print(f"{BLUE}JIIR'S FAMILY CONSTRUCTION - BACKEND API TESTS{RESET}")
    print(f"{BLUE}Backend URL: {BASE_URL}{RESET}")
    print(f"{BLUE}{'='*80}{RESET}")
    
    # Contact Form Tests
    print(f"\n{YELLOW}{'='*80}{RESET}")
    print(f"{YELLOW}CONTACT FORM API TESTS (POST /api/contact){RESET}")
    print(f"{YELLOW}{'='*80}{RESET}")
    
    test_contact_valid_all_fields()
    test_contact_valid_without_phone()
    test_contact_invalid_email()
    test_contact_missing_name()
    test_contact_missing_email()
    test_contact_missing_message()
    test_contact_very_long_message()
    test_contact_exceeds_max_length()
    
    # Quote Request Tests
    print(f"\n{YELLOW}{'='*80}{RESET}")
    print(f"{YELLOW}QUOTE REQUEST API TESTS (POST /api/quote){RESET}")
    print(f"{YELLOW}{'='*80}{RESET}")
    
    test_quote_valid_all_fields()
    test_quote_valid_without_optional_fields()
    test_quote_invalid_email()
    test_quote_missing_required_fields()
    test_quote_project_type_residential()
    test_quote_project_type_commercial()
    test_quote_project_type_renovation()
    test_quote_project_type_other()
    test_quote_very_long_description()
    test_quote_exceeds_max_length()
    
    # GET Endpoints Tests
    print(f"\n{YELLOW}{'='*80}{RESET}")
    print(f"{YELLOW}GET ENDPOINTS TESTS{RESET}")
    print(f"{YELLOW}{'='*80}{RESET}")
    
    test_get_contact_submissions()
    test_get_quote_requests()
    
    # Error Handling Tests
    print(f"\n{YELLOW}{'='*80}{RESET}")
    print(f"{YELLOW}ERROR HANDLING TESTS{RESET}")
    print(f"{YELLOW}{'='*80}{RESET}")
    
    test_malformed_json_contact()
    test_empty_body_contact()
    test_xss_attempt_contact()
    test_sql_injection_attempt()
    
    # Print Summary
    print_summary()
    
    # Return exit code based on test results
    return 0 if test_results["failed"] == 0 else 1


if __name__ == "__main__":
    exit(main())
