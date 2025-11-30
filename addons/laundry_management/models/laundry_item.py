from odoo import models, fields

class LaundryItem(models.Model):
    _name = 'laundry.item'
    _description = 'Laundry Item'

    order_id = fields.Many2one('laundry.order', string="Order", required=True, ondelete='cascade')

    garment_type = fields.Selection([
        ('shirt', 'Shirt'),
        ('pant', 'Pant'),
        ('suit', 'Suit'),
        ('jacket', 'Jacket'),
        ('other', 'Other')
    ], string="Garment Type", required=True)

    service_type = fields.Selection([
        ('wash', 'Wash'),
        ('iron', 'Iron'),
        ('dryclean', 'Dry Clean')
    ], string="Service Type", required=True)

    quantity = fields.Integer(default=1, string="Quantity")
    price = fields.Float(string="Price")

    barcode = fields.Char(string="Barcode")
