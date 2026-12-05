from unittest.mock import patch
from src.dashboard_views import _check_rate_limit


def test_rate_limit_allows_within_quota():
    fake_session = {}
    with patch("src.dashboard_views.st.session_state", fake_session):
        assert _check_rate_limit("scan_timestamps", max_requests=3, window_seconds=60) is True
        assert _check_rate_limit("scan_timestamps", max_requests=3, window_seconds=60) is True
        assert _check_rate_limit("scan_timestamps", max_requests=3, window_seconds=60) is True


def test_rate_limit_blocks_excess_requests():
    fake_session = {}
    with patch("src.dashboard_views.st.session_state", fake_session):
        for _ in range(3):
            _check_rate_limit("enroll_timestamps", max_requests=3, window_seconds=60)

        # 4th request within 60 seconds must be blocked
        assert _check_rate_limit("enroll_timestamps", max_requests=3, window_seconds=60) is False
