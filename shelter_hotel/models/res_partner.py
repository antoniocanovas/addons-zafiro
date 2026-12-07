from odoo import _, api, fields, models


class ResPartner(models.Model):
    _inherit = 'res.partner'


    def _get_shelter_reservations_count(self):
        for record in self:
            record.shelter_reservation_count = self.env['shelter.reservation'].search_count([('home_id', '=', record.id)])
    shelter_reservation_count = fields.Integer('Reservations', compute=_get_shelter_reservations_count, store=False)

    def _get_shelter_rooms_count(self):
        for record in self:
            record.shelter_room_count = self.env['shelter.room'].search_count([('home_id', '=', record.id)])
    shelter_room_count = fields.Integer('Reservations', compute=_get_shelter_rooms_count, store=False)
