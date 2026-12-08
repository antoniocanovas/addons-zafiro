import hashlib
import json
import logging

from odoo import SUPERUSER_ID, api
from odoo.tools import file_open

_logger = logging.getLogger(__name__)

# Backend colors customized with MuK Backend Theme in 16.0 ($o-brand-odoo / $o-brand-primary)
ZAFIRO_COLORS = {'color_brand': '#7691c7', 'color_primary': '#f9bd73'}

# Header contact shown in 16.0 (template_header_contact, removed in 19.0)
HEADER_CONTACT = [
    ('+1 555-555-5556', '+34 644 643 673'),
    ('info@yourcompany.example.com', 'zafiroprotectora@gmail.com'),
    ('info@sucompañía.example.com', 'zafiroprotectora@gmail.com'),
]
# base/static/img/res_company_logo.png of 17.0, set by the muk_web_appsbar install hook
APPBAR_PLACEHOLDER_17_SHA1 = 'd5cce68bf4bb4ab57beaf766f3fb775cf8df0c83'
# Website-specific copies (COW) that hold Zafiro's own content: kept as they are
# (not header_call_to_action: same "Contáctenos" button as 19.0, whose variants need the 19.0 arch)
KEEP_WEBSITE_VIEWS = {
    'website.footer_custom',
    'website.footer_copyright_company_name',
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
    _disable_product_terms(env)
    _set_header_contact(env)
    _archive_unused_pricelists(env)
    _set_appbar_image(env)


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


def _disable_product_terms(env):
    """ Zafiro emptied the shop "Terms and Conditions" block (30-day money-back, shipping) in 16.0;
        in 19.0 it is a new template (product_terms_and_conditions): disable it on every website. """
    view = env.ref('website_sale.product_terms_and_conditions', raise_if_not_found=False)
    if not view:
        return
    for website in env['website'].search([]):
        # Writing with a website in context creates the website-specific copy, as the editor does
        view.with_context(website_id=website.id).write({'active': False})


def _set_header_contact(env):
    """ The 19.0 header shows placeholder phone and email: put Zafiro's in a website-specific copy. """
    view = env.ref('website.header_text_element', raise_if_not_found=False)
    if not view:
        return
    for website in env['website'].search([]):
        View = env['ir.ui.view'].with_context(website_id=website.id)
        view.with_context(website_id=website.id).write({'priority': view.priority})  # creates the copy
        copy = View.search([('key', '=', view.key), ('website_id', '=', website.id)], limit=1)
        env.cr.execute("SELECT arch_db FROM ir_ui_view WHERE id = %s", (copy.id,))
        arch = env.cr.fetchone()[0]
        for old, new in HEADER_CONTACT:
            arch = {lang: value.replace(old, new) for lang, value in arch.items()}
        env.cr.execute("UPDATE ir_ui_view SET arch_db = %s WHERE id = %s", (json.dumps(arch), copy.id))
    env['ir.ui.view'].invalidate_model(['arch_db'])
    env.registry.clear_cache('templates')


def _archive_unused_pricelists(env):
    """ Pricelists are disabled in settings. In 19.0 saving the settings then archives every active
        pricelist (and warns each time they are opened): archive now the ones without rules, which
        change no price. """
    if env.ref('product.group_product_pricelist') in env.ref('base.group_user').implied_ids:
        return
    env['product.pricelist'].search([('item_ids', '=', False)]).action_archive()


def _set_appbar_image(env):
    """ MuK apps bar (installed in 17.0) got Odoo's "Your logo" placeholder: use the company logo. """
    with file_open('base/static/img/res_company_logo.png', 'rb') as file:
        placeholders = {APPBAR_PLACEHOLDER_17_SHA1, hashlib.sha1(file.read()).hexdigest()}
    for company in env['res.company'].search([]):
        image = env['ir.attachment'].search([
            ('res_model', '=', 'res.company'), ('res_field', '=', 'appbar_image'), ('res_id', '=', company.id)])
        if company.logo and (not image or image.checksum in placeholders):
            company.appbar_image = company.logo
