import urllib.parse
from html.parser import HTMLParser

class LinkExtractor(HTMLParser):
    def __init__(self, base_url):
        super().__init__()
        self.base_url = base_url
        self.links = []
        self.text_content = []

    def handle_starttag(self, tag, attrs):
        if tag == 'a':
            for attr, value in attrs:
                if attr == 'href':
                    # Normalize URL and remove fragments
                    full_url = urllib.parse.urljoin(self.base_url, value)
                    full_url = urllib.parse.urlparse(full_url)._replace(fragment="").geturl()
                    if full_url.startswith('http'):
                        self.links.append(full_url)

    def handle_data(self, data):
        cleaned = data.strip()
        if cleaned:
            self.text_content.append(cleaned)