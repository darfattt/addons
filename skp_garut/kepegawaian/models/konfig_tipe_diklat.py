# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class TipeDiklat(models.Model):
    _name = "tipe.diklat"
    _description = "Jenjang Jenis Diklat"

    name = fields.Char(
        string='Jenjang Diklat',
        size=250,
        required=True,
    )
    tipe_diklat = fields.Selection(
        [
            ('kepemimpinan', 'Kepemimpinan'),
             ('fungsional', 'Fungsional'),
             ('teknik', 'Teknik'),
             ('kompetensi', 'Kompetensi')
        ],
        string='Tipe Diklat',
        required=True
    )