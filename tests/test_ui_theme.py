from src.ui_theme import (
    get_logo_base64,
    inject_silicon_valley_theme,
    render_hero_header,
    render_trust_and_info_sections,
    render_legal_disclaimer,
)


def test_logo_base64_returns_string():
    result = get_logo_base64()
    assert isinstance(result, str)


def test_ui_theme_functions_callable():
    assert callable(inject_silicon_valley_theme)
    assert callable(render_hero_header)
    assert callable(render_trust_and_info_sections)
    assert callable(render_legal_disclaimer)
