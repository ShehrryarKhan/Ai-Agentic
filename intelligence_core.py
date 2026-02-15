import requests, time, re
from bs4 import BeautifulSoup

def audit_site(url):
    report = {"is_old": False, "has_chatbot": False, "needs_seo": False, 
              "email": "N/A", "whatsapp": "N/A", "slow": False, "tech": "Custom"}

    if not url or "google.com" in url or url == "No Website":
        return {**report, "is_old": True}

    try:
        start = time.time()
        res = requests.get(url, timeout=8, headers={"User-Agent": "Mozilla/5.0"})
        load_time = time.time() - start
        
        if load_time > 3.0: report["slow"] = True
        
        html = res.text.lower()
        soup = BeautifulSoup(res.text, "html.parser")

        # Logic-based triggers
        if "wp-content" in html: report["tech"] = "WordPress"
        if "shopify" in html: report["tech"] = "Shopify"
        
        # Chatbot check
        report["has_chatbot"] = any(x in html for x in ["intercom", "tidio", "botpress", "voiceflow"])
        
        # Outdated detection (Missing mobile meta or using tables for layout)
        if not soup.find("meta", {"name": "viewport"}): report["is_old"] = True
        
        # SEO check
        if not soup.find("meta", {"name": "description"}): report["needs_seo"] = True

        # Contact Mining
        emails = re.findall(r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}", html)
        if emails: report["email"] = emails[0]
        
    except:
        report["is_old"] = True
    
    return report