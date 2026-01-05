from odoo import models,fields

class AccountMove(models.Model):
    _inherit = 'account.move'
    customer_reference=fields.Char(string="Customer Reference" )
    # sale_order_id=fields.Many2one('sale.order',string="Sale Order")

    sale_manager_id=fields.Many2one('res.users',string="Sales Manager")
    sales_tag_ids=fields.Many2many('sale.order.tag',string="Sales Tags")
    # partner_shipping_id=fields.Many2one('res.partner',string='delivery_address')