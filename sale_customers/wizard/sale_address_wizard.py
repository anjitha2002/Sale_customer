from odoo import fields, models, api

class SaleAddressWizard(models.TransientModel):
    _name = "sale.address.wizard"
    _description = "Address Wizard"

    partner_shipping_id=fields.Many2one('res.partner',string='delivery address')




    def action_confirm(self):

        sale= self.env['sale.order'].browse(
            self.env.context.get('active_id')
        )
        sale.partner_shipping_id=self.partner_shipping_id



