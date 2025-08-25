# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class Gelar(models.Model):
    _name = "gelar"
    _description = "Gelar Depan dan Belakang"

    name = fields.Char(
        string='Nama Gelar',
        size=64,
        required=True,
    )
    tipe_gelar = fields.Selection(
        [
            ('gelar_depan', 'Gelar Depan'),
            ('gelar_belakang', 'Gelar Belakang')
        ],
        string='Jenis Gelar',
        required=True,
        help='Contoh Gelar Depan :Dr. H.;H | Contoh Gelar Belakang :S.STP.,MAP;AM.KG '
    )