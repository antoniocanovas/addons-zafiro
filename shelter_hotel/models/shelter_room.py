from odoo import _, api, fields, models

import logging
_logger = logging.getLogger(__name__)


class ShelterRoom(models.Model):
    _name = 'shelter.room'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Shelter room for pets'

    home_id = fields.Many2one('res.partner', string='Home', store=True, required=True)
    location_id = fields.Many2one('stock.location', string='Location', store=True, related='home_id.location_id')
    city = fields.Char('City', related='home_id.city', store=True)
    state_id = fields.Many2one('res.country.state', string='State', store=True, related='home_id.state_id')
    country_id = fields.Many2one('res.country', string='Country', store=True, related='home_id.country_id')
    phone = fields.Char('Phone', related='home_id.phone', store=False)
    shelter_note = fields.Text('Notes', related='home_id.shelter_note', store=False)
    type = fields.Selection([('dog','Dog'),('cat','Cat')], store=True, string='Pet type')
    active = fields.Boolean('Active', default=True)
    date_begin = fields.Date('Date begin')
    date_end   = fields.Date('Date end')
    reservation_ids = fields.One2many('shelter.reservation', 'room_id', string='Reservations', store=True)

    @api.depends('reservation_ids.done', 'reservation_ids', 'active')
    def get_room_available(self):
        for record in self:
            record.available = record.active and all(record.reservation_ids.mapped('done'))
    available = fields.Boolean('Available', store=True, compute='get_room_available')

    @api.depends('home_id', 'date_begin', 'date_end', 'type')
    def get_room_name(self):
        for record in self:
            name = record.home_id.name or ""
            if record.type:       name += " - " + str(record.type)
            if record.date_begin: name += " (" + str(record.date_begin) + ")"
            record.name = name
    name = fields.Char('Name', store=True, compute='get_room_name', readonly=True)

    def _get_reservations_count(self):
        for record in self:
            record.reservation_count = self.env['shelter.reservation'].search_count([('room_id', '=', record.id)])
    reservation_count = fields.Integer('Reservations', compute=_get_reservations_count, store=False)