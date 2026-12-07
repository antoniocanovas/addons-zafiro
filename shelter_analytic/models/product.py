# -*- coding: utf-8 -*-
##############################################################################
#    License AGPL-3 - See http://www.gnu.org/licenses/agpl-3.0.html
#    Copyright (C) 2021 Serincloud S.L. All Rights Reserved
##############################################################################
from odoo import api, models


class ProductProduct(models.Model):
    _inherit = "product.product"

    @api.model_create_multi
    def create(self, vals_list):
        products = super().create(vals_list)
        products._create_pet_analytic_account()
        return products

    def write(self, vals):
        res = super().write(vals)
        if {'pet_ok', 'default_code'} & set(vals):
            self._create_pet_analytic_account()
        return res

    def _create_pet_analytic_account(self):
        """ Pets with an internal reference get an analytic account (code = reference)
            and an analytic distribution model for the product (product_analytic). """
        plan = self.env.company.shelter_analytic_plan or self.env.company._default_shelter_analytic_plan()
        if not plan:
            return
        for product in self.filtered(lambda p: p.pet_ok and p.default_code and not p.analytic_distribution_model_ids):
            account = self.env['account.analytic.account'].search([('code', '=', product.default_code)], limit=1)
            if not account:
                account = self.env['account.analytic.account'].create({
                    'code': product.default_code,
                    'name': product.name,
                    'plan_id': plan.id,
                })
            self.env['account.analytic.distribution.model'].create({
                'product_id': product.id,
                'analytic_distribution': {str(account.id): 100},
                'company_id': account.company_id.id,
            })
