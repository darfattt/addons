# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class KelasJabatan(models.Model):
    _name = "kelas.jabatan"
    _description = "Kelas Jabatan"

    name = fields.Char(
        string='Nama Kelas Jabatan',
        size=256,
        required=True,
    )
    kode = fields.Char(
        string='Kode Kelas Jabatan',
        size=12,
    )
    deskripsi = fields.Text(
        string='Deskripsi'
    )