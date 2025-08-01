def scrape_facebook_ads(url):
    if "facebook.com" not in url:
        raise ValueError("URL inválida")
    # Aquí iría el scraping real con Playwright, etc.
    return f"✅ Scrape exitoso de: {url}"
