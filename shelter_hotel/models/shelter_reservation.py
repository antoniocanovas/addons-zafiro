from odoo import _, api, fields, models

import logging
_logger = logging.getLogger(__name__)


class ShelterReservation(models.Model):
    _name = 'shelter.reservation'
    _inherit = ['mail.thread', 'mail.activity.mixin']
    _description = 'Room reservations for pets'

    pet_id  = fields.Many2one('product.product', string='Pet', store=True,
                              domain=[('pet_ok','=',True),('stage_pp_id.code','not in',['preadoption','done'])])
    product_tmpl_id = fields.Many2one('product.template', store=True, related='pet_id.product_tmpl_id')
    room_id     = fields.Many2one('shelter.room', string='Room', store=True)
    home_id     = fields.Many2one('res.partner', string='Home', store=True, related='room_id.home_id')
    location_id = fields.Many2one('stock.location', string='Location', store=True, related='room_id.location_id')
    city        = fields.Char('City', store=True, related='home_id.city')
    type        = fields.Selection(related='room_id.type')
    date_begin  = fields.Date('Begin', store=True)
    date_end    = fields.Date('End', store=True)
    comment     = fields.Text('Notes')
    done        = fields.Boolean('Done', default=False, store=True)

    @api.depends('pet_id', 'room_id.home_id')
    def get_room_name(self):
        for record in self:
            name = record.pet_id.name or ""
            if record.room_id.home_id: name += "(" + record.room_id.home_id.name + ")"
            record.name = name
    name = fields.Char('Name', store=True, compute='get_room_name', readonly=True)