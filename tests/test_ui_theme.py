from unittest.mock import patch
from src.ui_theme import apply_silicon_valley_theme, render_pricing_footer


@patch("src.ui_theme.st.markdown")
def test_apply_silicon_valley_theme_renders_brand_and_logo(mock_markdown):
    apply_silicon_valley_theme()
    combined_html = " ".join(call.args[0] for call in mock_markdown.call_args_list)
    assert "TENVORA SHIELD" in combined_html
    assert "<svg" in combined_html


@patch("src.ui_theme.st.expander")
@patch("src.ui_theme.st.columns")
@patch("src.ui_theme.st.markdown")
def test_render_pricing_footer_displays_plans_and_legal(mock_markdown, mock_columns, mock_expander):
    mock_col = mock_columns.return_value.__enter__.return_value
    mock_columns.return_value = [mock_col, mock_col, mock_col]
    render_pricing_footer()
    combined_html = " ".join(call.args[0] for call in mock_markdown.call_args_list)
    assert "STARTUP PRO SHIELD" in combined_html
    assert "AGENCY" in combined_html
    assert "PKR 3,900" in combined_html
    assert "PKR 12,000" in combined_html
