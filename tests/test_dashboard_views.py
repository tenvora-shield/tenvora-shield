from src.dashboard_views import (
    _get_sample_audit_bundle,
    _check_rate_limit,
    render_dashboard,
)


def test_sample_audit_bundle_structure():
    bundle = _get_sample_audit_bundle()
    assert bundle["is_demo"] is True
    assert bundle["scan"]["domain"] == "demo-enterprise.io"
    assert len(bundle["scan"]["findings"]) == 4
    assert "cbom" in bundle
    assert "repairs" in bundle
    assert "forecast" in bundle


def test_dashboard_functions_callable():
    assert callable(render_dashboard)
    assert callable(_check_rate_limit)
