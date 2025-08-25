# Copyright 2017-20 ForgeFlow S.L.
# License AGPL-3.0 or later (http://www.gnu.org/licenses/agpl).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError


class SaleOrder(models.Model):
    _inherit = "sale.order"

    external_order_id = fields.Char(string='Order ID')
    slug_share = fields.Char(string='Slug Share')
    isinitiator = fields.Boolean(string='Is Initiator')
    isfirstorder = fields.Boolean(string='Is First Order')
    jam_order = fields.Datetime(string='Jam Order')
    external_transacting_user_id = fields.Char(string='Transacting User ID')
    promo_code = fields.Char(string='Promo Code')
    external_transaction_id = fields.Char(string='Transaction ID')
    value_promo = fields.Float(string='Value Promo')
    payment = fields.Char(string='Payment')
    existing_vehicle_id = fields.Char(string='Existing Vehicle ID')
    external_date = fields.Datetime(string='Date')
    external_location_id = fields.Char(string='Location')
    purchase_type = fields.Char(string='Purchase Type')
    delivery_type = fields.Char(string='Delivery Type')
    notes = fields.Char(string='Notes')