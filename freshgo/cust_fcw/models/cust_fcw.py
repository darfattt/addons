import logging

from odoo import api, fields, models, _
from odoo.exceptions import UserError, ValidationError
from odoo.tools.safe_eval import safe_eval

_logger = logging.getLogger(__name__)


class res_partner_custom(models.Model):

    _inherit = 'res.partner'

    is_reseller = fields.Boolean('Reseller')
    is_direct_customer = fields.Boolean('Direct Customers')