import re
from urllib.parse import urlparse


class URLParser:
    def __init__(self, url):
        self.url = url
        self.parsed = urlparse(url)

    def get_scheme(self):
        return self.parsed.scheme

    def get_domain(self):
        return self.parsed.netloc

    def get_path(self):
        return self.parsed.path

    def get_params(self):
        return self.parsed.query

    def get_fragment(self):
        return self.parsed.fragment

    def is_valid(self):
        return bool(self.parsed.scheme and self.parsed.netloc)
