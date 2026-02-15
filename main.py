import pandas as pd, os, shutil
from scraper_engine import get_maps_leads
from intelligence_core import audit_site

def cleanup_temp_files():
    """Manual trigger to clean up ghost Selenium folders."""
    count = 0
    temp_path = os.path.join(os.environ.get('TEMP', '/tmp'))
    for item in os.listdir(temp_path):
        if "scoped_dir" in item or "chrome_BITS" in item:
            shutil.rmtree(os.path.join(temp_path, item), ignore_errors=True)
            count += 1
    return count

def generate_ai_pitch(audit, name):
    """Simple AI Logic: If site has X weakness, offer Y solution."""
    if audit['is_old']:
        return f"Hey {name}, noticed your site isn't mobile-friendly. We modernize business sites for AI compatibility."
    if not audit['has_chatbot']:
        return f"Hi {name}, I saw you don't have a 24/7 AI receptionist. We can build one for you in 48 hours."
    return "Your site looks great! We can help with automated lead follow-ups via WhatsApp."

def run_agent(niche, location, limit):
    raw_leads = get_maps_leads(niche, location, limit)
    final_data = []
    
    for lead in raw_leads:
        audit = audit_site(lead['website'])
        
        # Professional Scoring
        score = 0
        if audit['is_old']: score += 40
        if not audit['has_chatbot']: score += 30
        if audit['slow']: score += 20
        
        processed = {**lead, **audit, "lead_score": score}
        processed['pitch'] = generate_ai_pitch(audit, lead['name'])
        final_data.append(processed)
    
    df = pd.DataFrame(final_data)
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{niche.lower().replace(' ','_')}_{location.lower().replace(' ','_')}_audit.csv"
    df.to_csv(filename, index=False)
    return filename

def run_global_scout(service):
    # Combined platform logic (placeholder for combined_intent_search)
    # Returns path to CSV
    pass