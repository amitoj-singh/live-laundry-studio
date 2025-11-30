from odoo import models, fields

class LaundryOrder(models.Model):
    _name = 'laundry.order'
    _description = 'Laundry Order'

    name = fields.Char(string="Order Number", required=True, copy=False,
                       readonly=True, default=lambda self: self.env['ir.sequence'].next_by_code('laundry.order'))

    customer_id = fields.Many2one('res.partner', string="Customer", required=True)

    order_date = fields.Date(default=fields.Date.today, string="Order Date")
    delivery_date = fields.Date(string="Delivery Date")

    item_ids = fields.One2many('laundry.item', 'order_id', string="Items")

    total_items = fields.Integer(compute='_compute_totals', store=True, string="Total Items")
    total_price = fields.Float(compute='_compute_totals', store=True, string="Total Price")

    state = fields.Selection([
        ('draft', 'Draft'),
        ('received', 'Received'),
        ('washing', 'Washing'),
        ('ironing', 'Ironing'),
        ('ready', 'Ready'),
        ('delivered', 'Delivered'),
    ], default='draft', string="Status", required=True)

    def action_received(self):
        self.state = 'received'

    def action_washing(self):
        self.state = 'washing'

    def action_ironing(self):
        self.state = 'ironing'

    def action_ready(self):
        self.state = 'ready'

    def action_delivered(self):
        self.state = 'delivered'

    def _compute_totals(self):
        for order in self:
            order.total_items = sum(order.item_ids.mapped('quantity'))
            order.total_price = sum(order.item_ids.mapped('price'))
