import unittest
import sys
import os
import json
import requests

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))


class TestPetStoreAPI(unittest.TestCase):
    
    BASE_URL = "https://petstore.swagger.io/v2"
    PET_ENDPOINT = f"{BASE_URL}/pet"
    
    @classmethod
    def setUpClass(cls):
        cls.created_pet_ids = []  # Track created pets for cleanup
    
    @classmethod
    def tearDownClass(cls):
        # Clean up: Delete all created pets
        for pet_id in cls.created_pet_ids:
            try:
                response = requests.delete(f"{cls.PET_ENDPOINT}/{pet_id}")
                print(f"Cleaned up pet ID: {pet_id} - Status: {response.status_code}")
            except Exception as e:
                print(f"Failed to cleanup pet ID {pet_id}: {e}")
    
    def test_create_pet_with_valid_data(self):
        pet_data = {
            "id": 0, 
            "category": {"id": 1, "name": "Dogs"},
            "name": "Buddy",
            "photoUrls": ["https://test.com/dog.jpg"],
            "tags": [{"id": 1, "name": "friendly"}],
            "status": "available"
        }
        
        response = requests.post(self.PET_ENDPOINT, json=pet_data, headers={"Content-Type": "application/json"})   
        self.assertEqual(response.status_code, 200, f"Expected status 200, got {response.status_code}")
        
        created_pet = response.json()
        self.assertIn("id", created_pet, "Response should contain pet ID")
        self.assertGreater(created_pet["id"], 0, "Pet ID should be greater than 0")
        self.assertEqual(created_pet["name"], "Buddy", "Pet name should match")
        self.assertEqual(created_pet["status"], "available", "Pet status should match")
        self.__class__.created_pet_ids.append(created_pet["id"])
        
        print(f"Pet created with ID: {created_pet['id']}")
    
    def test_create_pet_with_missing_required_fields(self):
        invalid_pet_data = {"id": 0,"status": "available"}
        
        response = requests.post(self.PET_ENDPOINT, json=invalid_pet_data, headers={"Content-Type": "application/json"})
        self.assertIn(response.status_code, [400], f"Expected error status code, got {response.status_code}")
        print(f"Pet not created with missing fields - Status: {response.status_code}")
    
    # GET OPERATIONS 
    
    def test_get_pet_by_valid_id(self):
        pet_data = {
            "id": 0,
            "category": {"id": 2, "name": "Cats"},
            "name": "Whiskers",
            "photoUrls": ["https://test.com/dog.jpg"],
            "tags": [{"id": 2, "name": "playful"}],
            "status": "available"
        }
        #First create
        create_response = requests.post(self.PET_ENDPOINT,json=pet_data,headers={"Content-Type": "application/json"})
        self.assertEqual(create_response.status_code, 200)
        created_pet = create_response.json()
        pet_id = created_pet["id"]
        self.__class__.created_pet_ids.append(pet_id)
        
        # get the created pet
        response = requests.get(f"{self.PET_ENDPOINT}/{pet_id}")
        self.assertEqual(response.status_code, 200,f"Expected status 200, got {response.status_code}")
        
        pet = response.json()
        self.assertEqual(pet["id"], pet_id, "Pet ID should match")
        self.assertEqual(pet["name"], "Whiskers", "Pet name should match")
        self.assertIn("status", pet, "Pet should have status field")
        
        print(f"Pet retrieved with ID: {pet_id}")
    
    def test_get_pet_by_invalid_id(self):
        invalid_id = 999
        response = requests.get(f"{self.PET_ENDPOINT}/{invalid_id}")
        
        self.assertEqual(response.status_code, 404,f"Expected status 404, got {response.status_code}")
        print(f"ID not found: {invalid_id}")
    
    # UPDATE (PUT) OPERATIONS 
    
    def test_update_pet(self):
        # create a pet
        pet_data = {
            "id": 0,
            "category": {"id": 1, "name": "Dogs"},
            "name": "Max",
            "photoUrls": ["https://test.com/dog.jpg"],
            "tags": [{"id": 1, "name": "loyal"}],
            "status": "available"
        }
        
        create_response = requests.post(self.PET_ENDPOINT,json=pet_data,headers={"Content-Type": "application/json"})
        self.assertEqual(create_response.status_code, 200)
        created_pet = create_response.json()
        pet_id = created_pet["id"]
        self.__class__.created_pet_ids.append(pet_id)
        
        # Update the pet
        updated_pet_data = {
            "id": pet_id,
            "category": {"id": 1, "name": "Dogs"},
            "name": "Max Updated",
            "photoUrls": ["https://test.com/dog.jpg", "https://test.com/dog2.jpg"],
            "tags": [{"id": 1, "name": "loyal"}, {"id": 2, "name": "energetic"}],
            "status": "sold"
        }
        
        response = requests.put(self.PET_ENDPOINT,json=updated_pet_data,headers={"Content-Type": "application/json"})
        self.assertEqual(response.status_code, 200,f"Expected status 200, got {response.status_code}")
        
        updated_pet = response.json()
        self.assertEqual(updated_pet["id"], pet_id, "Pet ID should remain the same")
        self.assertEqual(updated_pet["name"], "Max Updated", "Pet name should be updated")
        self.assertEqual(updated_pet["status"], "sold", "Pet status should be updated")
        print(f"Pet Updated with ID: {pet_id}")
    
    def test_update_pet_with_invalid_id(self):
        invalid_pet_data = {
            "id": 999,
            "category": {"id": 1, "name": "Dogs"},
            "name": "Invalid Pet",
            "photoUrls": [],
            "tags": [],
            "status": "available"
        }
        response = requests.put(self.PET_ENDPOINT,json=invalid_pet_data,headers={"Content-Type": "application/json"})

        if response.status_code == 200:
            pet = response.json()
            get_response = requests.get(f"{self.PET_ENDPOINT}/{pet['id']}")
            self.assertIn(get_response.status_code, [404, 400], "Pet should not exist after update")
        else:
            self.assertIn(response.status_code, [404, 400],f"Expected error status code, got {response.status_code}")
        
        print(f"Not updated with Invalid pet ID - Status: {response.status_code}")
        
    # DELETE OPERATIONS 
    
    def test_delete_pet_with_valid_id(self):
        # First create a pet
        pet_data = {
            "id": 0,
            "category": {"id": 1, "name": "Dogs"},
            "name": "ToBeDeleted",
            "photoUrls": [],
            "tags": [],
            "status": "available"
        }
        
        create_response = requests.post(self.PET_ENDPOINT,json=pet_data,headers={"Content-Type": "application/json"})
        self.assertEqual(create_response.status_code, 200)
        created_pet = create_response.json()
        pet_id = created_pet["id"]

        # Delete the pet
        response = requests.delete(f"{self.PET_ENDPOINT}/{pet_id}")
        self.assertEqual(response.status_code, 200,f"Expected status 200, got {response.status_code}")
        
        # Verify pet is deleted
        get_response = requests.get(f"{self.PET_ENDPOINT}/{pet_id}")
        self.assertEqual(get_response.status_code, 404,"Pet should not exist after deletion")
        print(f"Successfully deleted pet with ID: {pet_id}")
    
    def test_delete_pet_with_inval_id(self):
        invalid_id = 999
        response = requests.delete(f"{self.PET_ENDPOINT}/{invalid_id}")

        if response.status_code == 200:
            print(f"Delete returned 200 for invalid id")
        else:
            self.assertEqual(response.status_code, 404,f"Expected status 404, got {response.status_code}")
            print(f"404 Not found")
    
if __name__ == '__main__':
    unittest.main(verbosity=2)
