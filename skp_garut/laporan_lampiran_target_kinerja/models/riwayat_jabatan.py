# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class RiwayatJabatan(models.Model):
    _inherit = "riwayat.jabatan"

    @api.multi
    def name_get(self):
        res = []
        if self.env.context.get('show_jabatan_id', False):
            for record in self:
                name = record.jabatan_id.name
                res.append((record.id, name))
        else:
            for record in self:
                res.append((record.id, record.name))
        return res