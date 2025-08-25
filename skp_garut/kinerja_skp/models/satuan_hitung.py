# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class SatuanHitung(models.Model):
    _name = "satuan.hitung"
    _description = "Satuan Hitung Kuantitas"

    @api.one
    @api.constrains('name')
    def _check_unique_name_insensitive(self):
        model_ids = self.search([])
        all_names = [
                        model.name.lower().strip() for model in model_ids
                        if model.name and model.id != self.id
                    ]
        if self.name.lower().strip() in all_names:
            raise ValidationError(_('Nama Satuan Hitung Sudah Digunakan'))

    name = fields.Char(
        string='Satuan Hitung',
        size=25,
        required=True,
    )
    sequence = fields.Integer(
        string='Sequence',
        size=4,
    )
    deskripsi = fields.Text(
        string="Deskripsi"
    )
    active = fields.Boolean(
        string="Active"
    )