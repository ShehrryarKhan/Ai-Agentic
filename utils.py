import random, time, re

def human_delay(min_s=2, max_s=5):
    time.sleep(random.uniform(min_s, max_s))

def clean_filename(text):
    return "".join([c if c.isalnum() else "_" for c in text]).lower()

# (Add your email/phone extractors here)