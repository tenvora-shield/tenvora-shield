from src.dashboard_views import _get_sample_audit_bundle, _check_rate_limit, render_dashboard

def test_sample_audit_bundle_structure():
    bundle = _get_sample_audit_bundle()
    assert bundle["is_demo"] is True
    assert bundle["scan_data"]["target"] == "demo-enterprise.io"
    assert bundle["scan_data"]["weakness_finder"]["security_score"] == 68
    assert len(bundle["scan_data"]["weakness_finder"]["vulnerabilities"]) == 4

def test_dashboard_functions_callable():
    assert callable(render_dashboard)
    assert callable(_check_rate_limit)
