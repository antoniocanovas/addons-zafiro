import json
import logging

from odoo import SUPERUSER_ID, api

_logger = logging.getLogger(__name__)

# Backend colors customized with MuK Backend Theme in 16.0 ($o-brand-odoo / $o-brand-primary)
ZAFIRO_COLORS = {'color_brand': '#7691c7', 'color_primary': '#f9bd73'}

# Website-specific copies (COW) that hold Zafiro's own content: kept as they are
KEEP_WEBSITE_VIEWS = {
    'website.footer_custom',
    'website.footer_copyright_company_name',
    'website.header_call_to_action',
}
# Texts customized in 16.0 from the website editor, re-applied on the 19.0 templates (all languages)
WEBSITE_TEXT_FIXES = {
    'website_sale.header_cart_link': [('My Cart', 'Mis peludos'), ('Mi carrito', 'Mis peludos')],
    'website_sale.products_categories_list': [('All Products', 'Todos los peludos'),
                                              ('Todos los productos', 'Todos los peludos')],
}


def migrate(cr, version):
    env = api.Environment(cr, SUPERUSER_ID, {})
    _migrate_muk_colors(env)
    _reset_website_template_copies(env)


def _migrate_muk_colors(env):
    # 16.0 customized asset replaces /muk_web_theme/static/src/colors.scss, which no longer exists:
    # it breaks the asset bundles (backend and PDF reports).
    old_assets = env['ir.asset'].search([('path', '=like', '%/muk_web_theme/static/src/colors%')])
    old_files = env['ir.attachment'].search([('url', '=like', '/_custom/web._assets_primary_variables/muk_web_theme/%')])
    if not (old_assets or old_files):
        return
    old_assets.unlink()
    old_files.unlink()
    # Apply the same colors with muk_web_colors (19.0)
    settings = env['res.config.settings']
    editor = env['muk_web_colors.color_assets_editor']
    current = editor.get_color_variables_values(
        settings.COLOR_ASSET_LIGHT_URL, settings.COLOR_BUNDLE_LIGHT_NAME, settings.COLOR_FIELDS)
    current.update(ZAFIRO_COLORS)
    editor.replace_color_variables_values(
        settings.COLOR_ASSET_LIGHT_URL, settings.COLOR_BUNDLE_LIGHT_NAME,
        [{'name': name, 'value': value} for name, value in current.items()])


def _reset_website_template_copies(env):
    """ Website-specific copies of standard templates keep their 16.0 arch, which is not
        compatible with 19.0 (e.g. website.sale_get_order() in the cart link breaks every page).
        Reset them to the 19.0 template (keeping their active state) and re-apply Zafiro's texts.
        Pages, Zafiro content blocks, theme views and custom snippets are not touched. """
    cr = env.cr
    page_view_ids = env['website.page'].with_context(active_test=False).search([]).view_id.ids or [0]
    cr.execute("""
        SELECT copy.id, copy.key, std.arch_db
          FROM ir_ui_view copy
          JOIN ir_ui_view std ON std.key = copy.key AND std.website_id IS NULL
         WHERE copy.website_id IS NOT NULL
           AND copy.id NOT IN %s
           AND copy.key NOT IN %s
           AND copy.arch_db IS DISTINCT FROM std.arch_db
    """, (tuple(page_view_ids), tuple(KEEP_WEBSITE_VIEWS)))
    for view_id, key, arch in cr.fetchall():
        for old, new in WEBSITE_TEXT_FIXES.get(key, []):
            arch = {lang: value.replace(old, new) for lang, value in arch.items()}
        cr.execute("UPDATE ir_ui_view SET arch_db = %s WHERE id = %s", (json.dumps(arch), view_id))
        _logger.info("Website template copy %s (%s) reset to the 19.0 template", key, view_id)
    env['ir.ui.view'].invalidate_model(['arch_db'])
    env.registry.clear_cache('templates')
