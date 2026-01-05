from odoo import  fields, models,api
class SaleOrder(models.Model):
    _inherit = 'sale.order'


    sale_manager_id = fields.Many2one('res.users',
                                      string="Sales Manager")
    customer_reference = fields.Char(string="Customer Reference",default='New')

    sales_tag_ids = fields.Many2many('sale.order.tag',string="Tags")

    @api.model_create_multi
    def create(self, vals_list):
        for vals in vals_list:
            if vals.get('customer_reference','New') == 'New':
                vals['customer_reference']= self.env['ir.sequence'].next_by_code('sale.order.customer.reference') or 'New'
        return super(SaleOrder, self).create(vals)





    def _prepare_invoice(self):

        values=super()._prepare_invoice()
        values.update({
            'customer_reference': self.customer_reference,
            'sale_manager_id': self.sale_manager_id.id,

            'sales_tag_ids': [(6,0,self.sales_tag_ids.ids)],
            # 'partner_shipping_id': self.partner_shipping_id.id,
        })
        return values




    def action_address_wizard(self):
        self.ensure_one()
        return {
            'type': 'ir.actions.act_window',
            'name':'Add Address',
            'res_model': 'sale.address.wizard',
            'view_mode': 'form',
            'target': 'new',
            'context':{
                'active_id': self.id,
            }
        }

