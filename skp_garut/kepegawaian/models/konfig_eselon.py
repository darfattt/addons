# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class Eselon(models.Model):
    _name = "eselon"
    _description = "Eselon Pegawai"

    @api.one
    @api.constrains('name')
    def _check_unique_name_insensitive(self):
        model_ids = self.search([])
        all_names = [
                        model.name.lower().strip() for model in model_ids
                        if model.name and model.id != self.id
                    ]
        if self.name.lower().strip() in all_names:
            raise ValidationError(_('Nama Eselon Sudah Digunakan'))

    name = fields.Char(
        string='Eselon',
        size=25,
        required=True,
    )
    kode = fields.Char(
        string='Kode',
        size=8,
        required=True
    )
    sequence = fields.Integer(
        string='Sequence',
        size=8,
    )
    deskripsi = fields.Text(
        string="Deskripsi"
    )