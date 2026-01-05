from odoo import models, fields

class StockMove(models.Model):
    _inherit = 'stock.move'

    def _get_new_picking_values(self):
        vals = super()._get_new_picking_values()
        move = self[:1]
        if move.sale_line_id and move.sale_line_id.order_id:
            order = move.sale_line_id.order_id
            vals.update({
                'customer_reference': order.customer_reference,
                'sale_manager_id': order.sale_manager_id.id,
                'sales_tag_ids': [(6, 0, order.sales_tag_ids.ids)],
            })
        return vals