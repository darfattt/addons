# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import api, fields, models, tools


class RealisasiKinerjaSKPTahunanTolakPenilaian(models.TransientModel):
    _name = 'realisasi.kinerja.skp.tahunan.tolak.penilaian'

    catatan = fields.Text(string='Catatan',required=True)

    kinerja_skp_tahunan_id = fields.Many2one(
        string='Target Tahunan',
        comodel_name="kinerja.skp.tahunan"
    )
    @api.one
    def tolak_penilaian(self):
        kinerja_skp_tahunan = self.kinerja_skp_tahunan_id
        kinerja_skp_tahunan.catatan_realisasi_pejabat_penilai = self.catatan
        kinerja_skp_tahunan.set_tolak_penilaian_in_realisasi()


class RealisasiKinerjaSKPTahunanTolakVerifikasi(models.TransientModel):
    _name = 'realisasi.kinerja.skp.tahunan.tolak.verifikasi'

    catatan = fields.Text(string='Catatan',required=True)

    kinerja_skp_tahunan_id = fields.Many2one(
        string='Target Tahunan',
        comodel_name="kinerja.skp.tahunan"
    )
    @api.one
    def tolak_verifikasi(self):
        kinerja_skp_tahunan = self.kinerja_skp_tahunan_id
        kinerja_skp_tahunan.catatan_realisasi_verifikatur = self.catatan
        kinerja_skp_tahunan.set_tolak_verifikasi_in_realisasi()
