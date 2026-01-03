from locust import HttpUser, task, between
import random
import urllib.parse


class N11SearchUser(HttpUser):
    
    wait_time = between(2, 5)  

    SEARCH_KEYWORDS = [
        "telefon", "laptop", "çanta", "ayakkabı", "gömlek",
        "elektronik", "ev eşyası", "kitap", "oyuncak", "kozmetik",
        "spor", "müzik", "kamera", "tablet", "kulaklık",
        "saat", "gözlük", "çanta", "cüzdan", "şapka"
    ]
    
    def on_start(self):
        with self.client.get("/", name="01_Homepage", catch_response=True) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Homepage failed: {response.status_code}")
    
    @task(10)
    def search_basic(self):
        keyword = random.choice(self.SEARCH_KEYWORDS)
        encoded_keyword = urllib.parse.quote(keyword)
        
        with self.client.get(f"/arama?q={encoded_keyword}",name="02_Search_Basic",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                content_lower = response.text.lower()
                if any(word in content_lower for word in ["sonuç", "ürün", "product", "arama"]):
                    response.success()
                else:
                    response.failure("Search results page not properly loaded")
            else:
                response.failure(f"Status code: {response.status_code}")
    
    @task(3)
    def search_turkish_characters(self):
        turkish_keywords = ["çanta", "şapka", "üçgen", "öğrenci", "ışık", "ğ"]
        keyword = random.choice(turkish_keywords)
        encoded_keyword = urllib.parse.quote(keyword)
        
        with self.client.get(f"/arama?q={encoded_keyword}",name="03_Search_Turkish_Chars",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status code: {response.status_code}")
    
    @task(1)
    def search_long_query(self):
        long_query = "çok uzun bir arama sorgusu testi " * 5
        encoded_query = urllib.parse.quote(long_query)
        
        with self.client.get(f"/arama?q={encoded_query}",name="05_Search_Long_Query",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                response.success()
            else:
                response.failure(f"Status code: {response.status_code}")
    
    @task(2)
    def navigate_search_results(self):
        keyword = random.choice(self.SEARCH_KEYWORDS)
        encoded_keyword = urllib.parse.quote(keyword)
        
        # First perform search
        with self.client.get(f"/arama?q={encoded_keyword}",name="06_Search_Results_Page1",
            catch_response=True
        ) as response:
            if response.status_code == 200:
                with self.client.get(
                    f"/arama?q={encoded_keyword}&pg=2",name="07_Search_Results_Page2",
                    catch_response=True
                ) as page2_response:
                    if page2_response.status_code == 200:
                        page2_response.success()
                    else:
                        page2_response.failure(f"Page 2 status: {page2_response.status_code}")
                response.success()
            else:
                response.failure(f"Initial search failed: {response.status_code}")
    