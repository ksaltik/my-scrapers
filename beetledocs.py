import requests
from bs4 import BeautifulSoup
import markdownify
import os

# Sitemaps to parse
sitemaps = [
    "https://docs.beetle-track...../post-sitemap.xml",
    "https://docs.beetle-track...../page-sitemap.xml",
    "https://docs.beetle-track...../category-sitemap.xml"
]

# Output folder
output_dir = "beetle_docs_md"
os.makedirs(output_dir, exist_ok=True)

def get_urls_from_sitemap(sitemap_url):
    """Fetch sitemap and extract all <loc> URLs."""
    resp = requests.get(sitemap_url)
    soup = BeautifulSoup(resp.text, "lxml-xml")
    return [loc.text for loc in soup.find_all("loc")]

def scrape_to_markdown(url):
    """Fetch page HTML, extract content, convert to Markdown."""
    try:
        resp = requests.get(url)
        soup = BeautifulSoup(resp.text, "html.parser")
        # Adjust selector depending on theme
        content = soup.select_one("div.entry-content") or soup.select_one("article")
        if not content:
            print(f"No content found for {url}")
            return None
        html_content = str(content)
        md_content = markdownify.markdownify(html_content, heading_style="ATX")
        return md_content
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return None

def save_markdown(url, md_content):
    """Save Markdown file named after URL slug."""
    slug = url.strip("/").split("/")[-1] or "index"
    filename = os.path.join(output_dir, f"{slug}.md")
    with open(filename, "w", encoding="utf-8") as f:
        f.write(md_content)
    print(f"Saved {filename}")

# Main workflow
for sitemap in sitemaps:
    urls = get_urls_from_sitemap(sitemap)
    print(f"Found {len(urls)} URLs in {sitemap}")
    for url in urls:
        md = scrape_to_markdown(url)
        if md:
            save_markdown(url, md)