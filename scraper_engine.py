from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import tempfile, shutil, time

def get_maps_leads(niche, location, limit=10):
    # This creates a disposable directory for Chrome data
    temp_profile = tempfile.mkdtemp()
    
    opts = Options()
    opts.add_argument("--headless=new")
    opts.add_argument("--incognito") 
    opts.add_argument(f"--user-data-dir={temp_profile}")
    opts.add_argument("--disable-dev-shm-usage")
    opts.add_argument("--no-sandbox")
    opts.add_argument("--disk-cache-size=1") # Stop storing map tiles
    
    driver = webdriver.Chrome(options=opts)
    leads = []
    
    try:
        query = f"{niche} in {location}".replace(" ", "+")
        driver.get(f"https://www.google.com/maps/search/{query}")
        time.sleep(5) # Allow feed to load
        
        # Professional looping using indexing to avoid stale elements
        for i in range(limit):
            try:
                cards = driver.find_elements(By.CLASS_NAME, "hfpxzc")
                if i >= len(cards): break
                
                card = cards[i]
                name = card.get_attribute("aria-label")
                driver.execute_script("arguments[0].click();", card)
                time.sleep(2)
                
                # Extract URL
                website = "No Website"
                try:
                    website = driver.find_element(By.CSS_SELECTOR, "a[data-item-id='authority']").get_attribute("href")
                except: pass
                
                leads.append({"name": name, "website": website})
            except: continue
            
    finally:
        driver.quit()
        shutil.rmtree(temp_profile, ignore_errors=True) # RECLAIM SPACE IMMEDIATELY
        
    return leads