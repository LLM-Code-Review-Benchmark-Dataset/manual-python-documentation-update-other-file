from urllib.parse import urlparse


class UrlValidator:

    def validate_url(self, url: str) -> tuple[bool, bool]:
        """Validates a URL and returns (domain_valid, endpoint_valid)."""
        domain, endpoint = self._parse_url(url)
        domain_valid = self._is_domain_valid(domain)
        endpoint_valid = self._is_endpoint_valid(endpoint)
        return (domain_valid, endpoint_valid)

    def _parse_url(self, url: str) -> tuple[str, str]:
        """Extract domain and endpoint from URL."""
        parsed = urlparse(url)
        return (parsed.netloc, parsed.path)

    def _is_domain_valid(self, domain: str) -> bool:
        """Check if domain contains a dot and is longer than 10 characters."""
        if not domain:
            return False
        return '.' in domain and len(domain) > 10

    def _is_endpoint_valid(self, endpoint: str) -> bool:
        """Check if endpoint contains no hyphens or underscores."""
        return '-' not in endpoint and '_' not in endpoint
