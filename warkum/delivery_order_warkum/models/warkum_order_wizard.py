# -*- coding: utf-8 -*-
import logging
from odoo import api, fields, models, _
from odoo.exceptions import UserError
from itertools import groupby
from operator import itemgetter

_logger = logging.getLogger(__name__)

class WarkumOrderWizard(models.TransientModel):
    _name = 'warkum.order.wizard'

    warkum_order_raw_ids = fields.Many2many('warkum.order.raw')

    @api.model
    def default_get(self, fields_list):
        values = super(WarkumOrderWizard, self).default_get(fields_list)
        if 'warkum_order_raw_ids' not in fields_list:
            return values
        active_warkum_order_raw_ids = self.env['warkum.order.raw']
        if self.env.context['active_model'] == 'warkum.order.raw' and 'active_ids' in self.env.context:
            active_warkum_order_raw_ids = self.env['warkum.order.raw'].browse(self.env.context['active_ids'])
        
        values['warkum_order_raw_ids'] = [(6, 0, active_warkum_order_raw_ids.ids)]
        return values

    def process_order(self):
        _logger.info('Process Order')
        _logger.info(self)
        SaleOrder = self.env['sale.order']
        ResPartner = self.env['res.partner']
        ProductTemplate = self.env['product.template']
        StockPicking = self.env['stock.picking']
        if self.warkum_order_raw_ids:
            warkum_order_raw_ids = sorted(self.warkum_order_raw_ids, key = itemgetter('order_id'))
            for key, value in groupby(warkum_order_raw_ids,
                          key = itemgetter('order_id')):
                _logger.info(key)
                order_raw = next(value,{})
                if not order_raw.active :
                    continue
                if not 'NEW' == order_raw.state :
                    continue
                _logger.info(order_raw)
                partner = ResPartner.search([('mobile', '=', order_raw.drop_contact)])
                _logger.info(partner)
                if partner :
                    _logger.info('Found Partner')
                else :
                    partner = ResPartner.create(
                        {
                            'name' : order_raw.drop_name,
                            'mobile': order_raw.drop_contact
                        }
                        )
                order = SaleOrder.create({
                    'partner_id': partner.id,
                    'external_order_id': order_raw.order_id,
                    'slug_share': order_raw.slug_share,
                    'isinitiator': order_raw.isinitiator,
                    'isfirstorder':order_raw.item_detail,
                    'jam_order':order_raw.jam_order,
                    'external_transacting_user_id':order_raw.transacting_user_id,
                    'promo_code':order_raw.promo_code,
                    'external_transaction_id':order_raw.transaction_id,
                    'value_promo':order_raw.value_promo,
                    'payment':order_raw.payment,
                    'existing_vehicle_id':order_raw.existing_vehicle_id,
                    'external_date':order_raw.date,
                    'external_location_id':order_raw.location_id,
                    'purchase_type':order_raw.purchase_type,
                    })
                
                # first line
                product = ProductTemplate.search([('item_id', '=', order_raw.item_id)])
                if product :
                    self.env['sale.order.line'].create({
                        'name': order_raw.item_detail,
                        'product_id': product.id,
                        'product_uom_qty': order_raw.quantity,
                        'price_unit': order_raw.price_per_piece,
                        'order_id': order.id,
                        'company_id': order.company_id.id
                    })
                order_raw.state = 'ORDER_CREATED'
                order_raw.sale_order_number = order.name
                self.env['warkum.order.raw'].write(order_raw)
                #next line...
                for order_line_raw in value:
                    _logger.info('Find order : ')
                    _logger.info(order_line_raw.item_id)
                    product = ProductTemplate.search([('item_id', '=', order_line_raw.item_id)])
                    if product :
                        self.env['sale.order.line'].create({
                            'name': order_line_raw.item_detail,
                            'product_id': product.id,
                            'product_uom_qty': order_line_raw.quantity,
                            'price_unit': order_line_raw.price_per_piece,
                            'order_id': order.id,
                            'company_id': order.company_id.id,
                        })
                        order_line_raw.state = 'ORDER_CREATED'
                        order_line_raw.sale_order_number = order.name
                        self.env['warkum.order.raw'].write(order_line_raw)
                    else :
                        _logger.info('Product Not Found')
                
                #create line for promo
                if order.value_promo and order.promo_code :
                    service_promo = ProductTemplate.search([('item_id', '=', 'promo')])
                    if service_promo :
                        self.env['sale.order.line'].create({
                            'name': order_raw.promo_code,
                            'product_id': service_promo.id,
                            'product_uom_qty': 1,
                            'price_unit': order_raw.value_promo * -1,
                            'order_id': order.id,
                            'company_id': order.company_id.id
                        })
                if order :
                    _logger.info('Confirming order....')
                    order.action_confirm()
                    stock_picking = StockPicking.search([('origin', '=', order.name)])
                    if stock_picking :
                        _logger.info('Found Stock picing to complete delivery order....')
                        stock_picking.action_set_quantities_to_reservation()
                        stock_picking.button_validate()
