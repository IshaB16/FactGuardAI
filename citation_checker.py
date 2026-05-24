import re
import requests

def check_citations(text):
    results = []
    
    urls = extract_urls(text)
    for url in urls:
        status, reason = check_url(url)
        results.append({
            "citation": url,
            "status": status,
            "reason": reason
        })
        
    author_refs = extract_author_year(text)
    for ref in author_refs:
        status, reason = verify_author_year(ref)
        results.append({
            "citation": ref,
            "status": status,
            "reason": reason
        })
    
    return results

def extract_urls(text):
    """
    Extract URLs from the given text using regex.
    """
    
    url_pattern = r'https?://\S+'
    urls = re.findall(url_pattern, text)
    return urls

def check_url(url):
    """
    Check whether a URL is reachable.
    """
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return "Valid", "Link is reachable"
        else:
            return "Fake", f"Returned status code {response.status_code}"
    except:
        return "Fake", "Link not reachable"
    
def extract_author_year(text):
    """
    Extract simple author-year citations like 'Smith et al., 2023'.
    """
    pattern = r'[A-Z][a-zA-Z] + et al\., \d{4}'
    return re.findall(pattern, text)

def verify_author_year(citation):
    """
    Basic verification for author-year references.
    """
    return "Suspicious", "Could not automatically verify reference"