# -*- encoding: utf-8 -*-
##############################################################################
#    
#    OpenERP, Open Source Management Solution
#    Copyright (C) 2010 Savoir-faire Linux (<http://www.savoirfairelinux.com>).
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU General Public License for more details.
#
#    You should have received a copy of the GNU General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.     
#
##############################################################################

from odoo import fields, models

class WarkumOrderRaw(models.Model):
    _name = 'warkum.order.raw'
    
    order_id = fields.Char(string='Order ID', required=True)
    slug_share = fields.Char(string='Slug Share')
    drop_name = fields.Char(string='Drop Name')
    drop_contact = fields.Char(string='Drop Contact')
    isinitiator = fields.Boolean(string='Is Initiator')
    isfirstorder = fields.Boolean(string='Is First Order')
    item_detail = fields.Char(string='Item Detail', required=True)
    quantity = fields.Integer(string='Quantity',required=True)
    total_value = fields.Float(string='Total Value')
    value_promo = fields.Float(string='Value Promo')
    amount = fields.Float(string='Amount')
    jam_order = fields.Datetime(string='Jam Order')
    transacting_user_id = fields.Char(string='Transacting User ID')
    price_per_piece = fields.Float(string='Price Per Piece')
    promo_code = fields.Char(string='Promo Code')
    transaction_id = fields.Char(string='Transaction ID')
    item_id = fields.Char(string='Item ID',required=True)
    purchase_type = fields.Char(string='Purchase Type')
    delivery_type = fields.Char(string='Delivery Type')
    volume = fields.Float(string='Volume')
    weight = fields.Float(string='Weight')
    notes = fields.Char(string='Notes')
    payment = fields.Char(string='Payment')
    existing_vehicle_id = fields.Char(string='Existing Vehicle ID')
    date = fields.Datetime(string='Date')
    location_id = fields.Char(string='Location')
    state = fields.Char(string='Status',default='NEW')
    sale_order_number = fields.Char(string='Odoo Order Number', required=False)
    active = fields.Boolean(string='Active',default=True)