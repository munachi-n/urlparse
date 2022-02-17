from urllib.parse import urlparse, parse_qs, urlencode, urlunparse

class UrlUtil:
    @staticmethod
    def parse(url):
        return urlparse(url)
    
    @staticmethod
    def get_domain(url):
        parsed = urlparse(url)
        return parsed.netloc
    
    @staticmethod
    def get_path(url):
        parsed = urlparse(url)
        return parsed.path
    
    @staticmethod
    def get_params(url):
        parsed = urlparse(url)
        return parse_qs(parsed.query)
    
    @staticmethod
    def build(scheme, netloc, path="/", params="", query="", fragment=""):
        return urlunparse((scheme, netloc, path, params, query, fragment))
    
    @staticmethod
    def add_param(url, key, value):
        parsed = urlparse(url)
        params = parse_qs(parsed.query)
        params[key] = [value]
        new_query = urlencode(params, doseq=True)
        return UrlUtil.build(parsed.scheme, parsed.netloc, parsed.path, parsed.params, new_query, parsed.fragment)
