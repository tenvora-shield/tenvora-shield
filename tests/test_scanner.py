import pytest
from src.scanner import SecurityScannerError, TenvoraScanner


def test_ssrf_protection_blocks_localhost():
    scanner = TenvoraScanner()
    with pytest.raises(SecurityScannerError):
        scanner.run_full_scan("http://127.0.0.1")


def test_ssrf_protection_blocks_private_ip():
    scanner = TenvoraScanner()
    with pytest.raises(SecurityScannerError):
        scanner.run_full_scan("http://192.168.1.1")


def test_invalid_domain_raises_error():
    scanner = TenvoraScanner()
    with pytest.raises(SecurityScannerError):
        scanner.run_full_scan("thisdomaindoesnotexist123456.com")
