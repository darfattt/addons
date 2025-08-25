# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class ResCompany(models.Model):
    _inherit = 'res.company'

    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur', required=True)
    kepala_instansi_partner_id = fields.Many2one('res.partner', 'Kepala Instansi', required=True, domain=lambda self: [('is_pegawai', '=',True)])
    kode = fields.Char('Kode', size=12)
