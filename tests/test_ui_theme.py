from src.ui_theme import (
    get_tenvora_t_shield_svg,
    inject_silicon_valley_theme,
    render_hero_header,
    render_trust_and_info_sections,
    render_legal_disclaimer,
)

def test_tenvora_svg_returns_string():
    svg = get_tenvora_t_shield_svg(40)
    assert "<svg" in svg

def test_ui_theme_functions_callable():
    assert callable(inject_silicon_valley_theme)
    assert callable(render_hero_header)
    assert callable(render_trust_and_info_sections)
    assert callable(render_legal_disclaimer)
