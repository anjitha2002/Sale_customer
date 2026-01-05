from odoo import models,fields

class StockPicking(models.Model):

    _inherit = 'stock.picking'

    customer_reference = fields.Char(string="Customer Reference")

    sale_manager_id = fields.Many2one('res.users', string="Sales Manager")
    sales_tag_ids = fields.Many2many('sale.order.tag', string="Sales Tags")
