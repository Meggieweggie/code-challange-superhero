import requests

def run_tests():
    print("Running API tests...")
    
    print("\n1. GET /heroes")
    resp = requests.get("http://localhost:5000/heroes")
    print("Status:", resp.status_code)
    print("Data:", resp.json())
    
    print("\n2. GET /heroes/1")
    resp = requests.get("http://localhost:5000/heroes/1")
    print("Status:", resp.status_code)
    print("Data:", resp.json())
    
    print("\n3. GET /powers")
    resp = requests.get("http://localhost:5000/powers")
    print("Status:", resp.status_code)
    print("Data:", resp.json())
    
    print("\n4. GET /powers/1")
    resp = requests.get("http://localhost:5000/powers/1")
    print("Status:", resp.status_code)
    print("Data:", resp.json())
    
    print("\n5. PATCH /powers/1")
    payload = {"description": "Updated description with more than twenty characters"}
    resp = requests.patch("http://localhost:5000/powers/1", json=payload)
    print("Status:", resp.status_code)
    print("Data:", resp.json())
    
    print("\n6. POST /hero_powers")
    payload = {"strength": "Average", "power_id": 1, "hero_id": 3}
    resp = requests.post("http://localhost:5000/hero_powers", json=payload)
    print("Status:", resp.status_code)
    print("Data:", resp.json())

if __name__ == "__main__":
    run_tests()