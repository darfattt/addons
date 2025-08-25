# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class Jurusan(models.Model):
    _name = "jurusan"
    _description = "Jurusan"

    name = fields.Char(
        string='Jurusan Pendidikan',
        size=150,
        required=True,
    )
    deskripsi = fields.Text(
        string='Keterangan Jurusan'
    )
