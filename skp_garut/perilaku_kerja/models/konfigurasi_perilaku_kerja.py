# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class KonfigurasiPerilakuKerja(models.Model):
    _name = "konfigurasi.perilaku.kerja"
    _description = "Konfigurasi Perilaku Kerja"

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
        string='Nama',
        size=80,
        required=True,
    )
    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True)
    periode_bulan = fields.Selection(kinerja_skp_constant.PERIODE_BULAN, required=True,string='Periode Bulan')
    active = fields.Boolean('active',default=True)
    jumlah_apel_pagi =  fields.Integer('Jumlah Apel Pagi')
    jumlah_upacara_hari_besar = fields.Integer('Jumlah Upacara Hari Besar')
    jumlah_hari_kerja =  fields.Integer('Jumlah Hari Kerja (Hari)')
    jumlah_jam_kerja = fields.Integer('Jumlah Jam Kerja (Jam)')
    deskripsi =  fields.Text('Deskripsi')