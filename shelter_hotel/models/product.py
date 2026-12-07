from odoo import _, api, fields, models


class ProductProduct(models.Model):
    _inherit = 'product.product'

    def _get_pet_reservations_count(self):
        for record in self:
            record.pet_reservation_count = self.env['shelter.reservation'].search_count([('pet_id', '=', record.id)])
    pet_reservation_count = fields.Integer('Reservations', compute=_get_pet_reservations_count, store=False)



class ProductTemplate(models.Model):
    _inherit = 'product.template'

    def _get_pet_pt_reservations_count(self):
        for record in self:
            record.pet_pt_reservation_count = self.env['shelter.reservation'].search_count([('product_tmpl_id', '=', record.id)])
    pet_pt_reservation_count = fields.Integer('Reservations', compute=_get_pet_pt_reservations_count, store=False)
