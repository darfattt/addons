# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class UnitKerja(models.Model):
    _name = "unit.kerja"
    _description = "Unit Kerja"

    name = fields.Char(
        string='Nama Unit Kerja',
        size=256,
        required=True,
    )
    kode = fields.Char(
        string='Kode Unit Kerja',
        size=12,
    )
    parent_id = fields.Many2one(
        string='Induk Unit Kerja',
        comodel_name='unit.kerja',
    )
    company_id = fields.Many2one(
        string='SKPD',
        comodel_name='res.company',
        required=True
    )
    deskripsi = fields.Text(
        string='Deskripsi'
    )