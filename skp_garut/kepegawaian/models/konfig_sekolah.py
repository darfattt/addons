# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class Sekolah(models.Model):
    _name = "sekolah"
    _description = "Nama Sekolah"

    name = fields.Char(
        string='Nama Sekolah',
        size=200,
        required=True,
    )
    lokasi = fields.Char(
        string='Lokasi Sekolah',
        size=150,
        required=True,
    )
    tipe_sekolah = fields.Selection(
        [
            ('sma', 'SMA'),
            ('smk', 'SMK'),
            ('stm', 'STM'),
            ('politeknik', 'Politeknik'),
            ('universitas', 'Universitas'),
            ('sekolah_tinggi', 'Sekolah Tinggi'),
            ('institut', 'Institut'),
            ('lainnya', 'Lainnya')
        ],
        string='Tipe',
    )