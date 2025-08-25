# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class Jabatan(models.Model):
    _inherit = 'jabatan'

    @api.multi
    def name_get(self):
        res = []
        #print "name_gate_jabatan"
        for record in self:
            name = record.kode + ' - ' + record.name
            res.append((record.id, name))
        #print res
        return res
