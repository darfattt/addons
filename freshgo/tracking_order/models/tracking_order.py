import logging

from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools.safe_eval import safe_eval

_logger = logging.getLogger(__name__)


class tracking_order(models.Model):
    _name = 'tracking.order'
    _description = "Tracking Order"


    name = fields.Char('Name')
    date_order = fields.Datetime(string='Order Date',default=fields.Datetime.now)
    partner_id = fields.Many2one('res.partner', string='Customer',readonly=True)
    pos_id = fields.Many2one('pos.order',string='POS',readonly=True)
    sales_id = fields.Many2one('sale.order',string='Sales',readonly=True)
    reference = fields.Char('Reference')
    amount = fields.Float('Total')
    state = fields.Selection(
        [('draft', 'New'),('confirm', 'Order Diterima'), ('packing', 'Packing'), ('delivery', 'Delivery'), ('done', 'Done')],
        'Status', default='draft')
    picking_id = fields.Many2one('stock.picking', string='Picking', readonly=True, copy=False)
    user_id = fields.Many2one('res.users', string='Salesman', readonly=True, copy=False)

class PosOrder(models.Model):
    _inherit = 'pos.order'

    @api.multi
    def action_pos_order_paid(self):
        if not self.test_paid():
            raise UserError(_("Order is not paid."))
        self.write({'state': 'paid'})
        self.create_picking()
        self.create_tracking()

    def create_tracking(self):
        tracking = self.env['tracking.order']
        for order in self:
            vals = {
                'name': self.env['ir.sequence'].get_sequence_tracking(self._cr, self._uid, 'TRC/'),
                'reference': order.name,
                'partner_id': order.partner_id.id,
                'date_order': order.date_order,
                'picking_id': self.picking_id.id,
                'pos_id': self.id,
                'state':'draft',
                'amount':order.amount_total,
                'user_id':self.user_id.id,

            }
            tracking.create(vals)

class SaleOrder(models.Model):
    _inherit = 'sale.order'

    @api.multi
    def action_confirm(self):
        for order in self:
            order.state = 'sale'
            order.confirmation_date = fields.Datetime.now()
            if self.env.context.get('send_email'):
                order.force_quotation_send()
            order.order_line._action_procurement_create()
            self.create_tracking()
        if self.env['ir.values'].get_default('sale.config.settings', 'auto_done_setting'):
            self.action_done()
        return True

    def create_tracking(self):
        tracking = self.env['tracking.order']
        for order in self:
            picking = self.env['stock.picking'].search([('origin','=',order.name)])
            if picking :
                picking_id = picking[0].id
            else :
                picking_id = False
            print picking
            print '--------------------'
            vals = {
                'name': self.env['ir.sequence'].get_sequence_tracking(self._cr, self._uid, 'TRC/'),
                'reference': order.name,
                'partner_id': order.partner_id.id,
                'date_order': order.date_order,
                'picking_id': picking_id,
                'sales_id': self.id,
                'state':'draft',
                'amount':order.amount_total,
                'user_id':self.user_id.id,

            }
            tracking.create(vals)

class dym_sequence(models.Model):
    _inherit = 'ir.sequence'

    def get_sequence_tracking(self, cr, uid, first_prefix, padding=5, context=None):
        ids = self.search([('name', '=', first_prefix), ('padding', '=', padding)])
        if not ids:
            prefix = first_prefix + '%(y)s%(month)s' + '/'
            ids = self.create({'name': first_prefix,
                               'implementation': 'no_gap',
                               'prefix': prefix,
                               'padding': padding})

        return self.get_id(ids.id)

