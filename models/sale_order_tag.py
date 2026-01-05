from odoo import fields,models

class SaleOrderTag(models.Model):
    _name = "sale.order.tag"
    _description = "Sales Order Tag"

    name = fields.Char(string="Name")
    color=fields.Integer(string="Color",)
