from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    hide_cart = fields.Boolean(
        'Hide Cart',
        help="Hide 'Add to Cart' on the website and show 'Contact Us' instead.",
    )

    def _get_additionnal_combination_info(self, product_or_template, quantity, uom, date, website):
        # Reuse the native "prevent zero price sale" flow (templates + JS) for products with hide_cart
        info = super()._get_additionnal_combination_info(product_or_template, quantity, uom, date, website)
        if product_or_template.hide_cart:
            info.update(prevent_zero_price_sale=True, compare_list_price=0, has_discounted_price=False)
        return info

    def _website_show_quick_add(self):
        return not self.hide_cart and super()._website_show_quick_add()


class ProductProduct(models.Model):
    _inherit = 'product.product'

    def _website_show_quick_add(self):
        return not self.hide_cart and super()._website_show_quick_add()

    def _is_add_to_cart_allowed(self):
        return not self.hide_cart and super()._is_add_to_cart_allowed()
