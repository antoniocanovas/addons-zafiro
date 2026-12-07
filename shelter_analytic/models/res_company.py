from odoo import api, fields, models


class ResCompany(models.Model):
    _inherit = 'res.company'

    def _default_shelter_analytic_plan(self):
        return self.env.ref('shelter_analytic.analytic_plan_pets', raise_if_not_found=False)

    shelter_analytic_plan = fields.Many2one('account.analytic.plan', 'Shelter Analytic Plan',
                                            default=_default_shelter_analytic_plan)

    @api.model
    def _set_default_shelter_analytic_plan(self):
        plan = self._default_shelter_analytic_plan()
        if plan:
            self.sudo().search([('shelter_analytic_plan', '=', False)]).shelter_analytic_plan = plan
