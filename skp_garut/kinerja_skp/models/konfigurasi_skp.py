# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class KonfigurasiSKP(models.Model):
    _name = "konfigurasi.skp"
    _description = "Konfigurasi SKP"

    @api.one
    @api.constrains('name')
    def _check_unique_name_insensitive(self):
        model_ids = self.search([])
        all_names = [
                        model.name.lower().strip() for model in model_ids
                        if model.name and model.id != self.id
                    ]
        if self.name.lower().strip() in all_names:
            raise ValidationError(_('Nama Konfigurasi Sudah Digunakan'))

    @api.one
    @api.constrains('kode')
    def _check_unique_code_insensitive(self):
        model_ids = self.search([])
        all_names = [
                        model.kode.lower().strip() for model in model_ids
                        if model.kode and model.id != self.id
                    ]
        if self.kode.lower().strip() in all_names:
            raise ValidationError(_('Kode Konfigurasi Sudah Digunakan'))

    name = fields.Char(
        string='Nama',
        size=80,
        required=True,
    )
    kode = fields.Char(
        string='Kode',
        size=25,
        required=True,
    )
    deskripsi = fields.Text(
        string="Deskripsi"
    )
    active = fields.Boolean(
        string="Active",
        default=True
    )
    tipe = fields.Selection([('lain_lain', 'Lain-Lain'),
                              ('nilai', 'Penilaian'),
                               ], 'Tipe', required=True)

    nilai_integer = fields.Integer('Nilai Integer')
    nilai_float = fields.Float('Nilai Float')
    nilai_string = fields.Char('Nilai String', size=512)
