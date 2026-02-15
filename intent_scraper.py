from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.common.by import By
import time, random

BAD_WORDS = ["job","hiring","intern","vacancy","position","roles","apply","salary"]

def human_delay(min_sec=2,max_sec=5):
    time.sleep(random.uniform(min_sec,max_sec))

def scrape_upwork(service, max_results=20):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1920,1080)

    driver.get(f"https://www.upwork.com/search/jobs/?q={service.replace(' ','%20')}")
    human_delay(3,5)

    leads = []; collected=set()
    try:
        jobs = driver.find_elements(By.CSS_SELECTOR,"section.air-card-hover")
        for job in jobs[:max_results]:
            try:
                title = job.text.split("\n")[0]
                link = job.find_element(By.TAG_NAME,"a").get_attribute("href")
                if any(b in title.lower() for b in BAD_WORDS): continue
                if link in collected: continue
                leads.append({"Platform":"Upwork","Lead Name":title[:50],"Lead Link":link,"Lead Score":90})
                collected.add(link)
            except: continue
    except Exception as e: print("Upwork Error:", e)
    finally: driver.quit()
    return leads

def scrape_fiverr(service,max_results=20):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1920,1080)

    driver.get(f"https://www.fiverr.com/search/gigs?query={service.replace(' ','%20')}")
    human_delay(3,5)

    leads=[]; collected=set()
    try:
        gigs = driver.find_elements(By.CSS_SELECTOR,"a.gig-link")
        for gig in gigs[:max_results]:
            try:
                title = gig.text
                link = gig.get_attribute("href")
                if any(b in title.lower() for b in BAD_WORDS): continue
                if link in collected: continue
                leads.append({"Platform":"Fiverr","Lead Name":title[:50],"Lead Link":link,"Lead Score":85})
                collected.add(link)
            except: continue
    except Exception as e: print("Fiverr Error:", e)
    finally: driver.quit()
    return leads

def scrape_linkedin_intent(service, max_results=20):
    options = Options()
    options.add_argument("--headless=new")
    options.add_argument("--disable-blink-features=AutomationControlled")
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1920,1080)

    query = f"{service} site:linkedin.com/in OR site:linkedin.com/company"
    driver.get(f"https://www.google.com/search?q={query.replace(' ','+')}")
    human_delay(3,5)

    leads=[]; collected=set()
    try:
        results = driver.find_elements(By.CSS_SELECTOR,"div.yuRUbf > a")
        for r in results[:max_results]:
            link = r.get_attribute("href")
            title = r.text.strip()
            if any(b in title.lower() for b in BAD_WORDS): continue
            if link in collected: continue
            if "linkedin.com" in link:
                leads.append({"Platform":"LinkedIn","Lead Name":title[:50],"Lead Link":link,"Lead Score":80})
                collected.add(link)
    except Exception as e: print("LinkedIn Error:", e)
    finally: driver.quit()
    return leads

def combined_intent_search(service, max_results=20):
    """Combine all platforms into one lead list."""
    leads=[]
    leads.extend(scrape_upwork(service,max_results))
    leads.extend(scrape_fiverr(service,max_results))
    leads.extend(scrape_linkedin_intent(service,max_results))
    # Remove duplicates
    seen=set()
    final=[]
    for l in leads:
        if l["Lead Link"] not in seen:
            final.append(l)
            seen.add(l["Lead Link"])
    return final
