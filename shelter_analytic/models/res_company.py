from odoo import fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    shelter_analytic_plan = fields.Many2one('account.analytic.plan', 'Shelter Analytic Plan')
