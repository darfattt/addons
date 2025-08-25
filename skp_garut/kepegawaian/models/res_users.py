# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class ResUsers(models.Model):
    _inherit = 'res.users'

    # @api.multi
    # def create(self, vals):
    #     res = super(ResUsers, self).create(vals)
    #     partner_id = res.partner_id
    #     values = {
    #         'user_id': res.id,
    #     }
    #     partner_id.write(values)
    #     return res
