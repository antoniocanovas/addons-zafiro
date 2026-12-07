from odoo import fields, models


class ProductTemplate(models.Model):
    _inherit = 'product.template'

    hide_cart = fields.Boolean(
        'Hide Cart',
        help="Hide 'Add to Cart' on the website and show 'Contact Us' instead.",
    )

    def _get_combination_info(self, combination=False, product_id=False, add_qty=1, pricelist=False,
                              parent_combination=False, only_template=False):
        # Reuse the native "prevent zero price sale" flow (templates + JS) for products with hide_cart
        info = super()._get_combination_info(
            combination=combination, product_id=product_id, add_qty=add_qty, pricelist=pricelist,
            parent_combination=parent_combination, only_template=only_template)
        if self.hide_cart and self.env.context.get('website_id'):
            info['prevent_zero_price_sale'] = True
        return info

    def _website_show_quick_add(self):
        return not self.hide_cart and super()._website_show_quick_add()


class ProductProduct(models.Model):
    _inherit = 'product.product'

    def _website_show_quick_add(self):
        return not self.hide_cart and super()._website_show_quick_add()

    def _is_add_to_cart_allowed(self):
        return not self.hide_cart and super()._is_add_to_cart_allowed()
