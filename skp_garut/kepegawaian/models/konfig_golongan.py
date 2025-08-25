# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class Golongan(models.Model):
    _name = "golongan"
    _description = "Golongan Pegawai"

    @api.one
    @api.constrains('name')
    def _check_unique_name_insensitive(self):
        model_ids = self.search([])
        all_names = [
            model.name.lower().strip() for model in model_ids
            if model.name and model.id != self.id
            ]
        if self.name.lower().strip() in all_names:
            raise ValidationError(_('Nama Golongan Sudah Digunakan'))

    name = fields.Char(
        string='Golongan/Ruang',
        size=12,
        required=True,
    )
    golongan = fields.Integer(
        string='Golongan',
        required=True,
    )
    ruang = fields.Char(
        string='Ruang',
        size=12,
    )
    level = fields.Integer(
        string='Level',
        required=True,
    )
    deskripsi = fields.Text(
        string="Deskripsi"
    )