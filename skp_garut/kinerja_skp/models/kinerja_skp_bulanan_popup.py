# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import api, fields, models, tools


class KinerjaSKPBulananTolakPenilaian(models.TransientModel):
    _name = 'kinerja.skp.bulanan.tolak.penilaian'

    catatan = fields.Text(string='Catatan',required=True)

    kinerja_skp_bulanan_id = fields.Many2one(
        string='Target Bulanan',
        comodel_name="kinerja.skp.bulanan"
    )
    @api.one
    def tolak_penilaian(self):
        kinerja_skp_bulanan = self.kinerja_skp_bulanan_id
        kinerja_skp_bulanan.catatan_pejabat_penilai = self.catatan
        kinerja_skp_bulanan.set_tolak_penilaian()


class KinerjaSKPBulananTolakVerifikasi(models.TransientModel):
    _name = 'kinerja.skp.bulanan.tolak.verifikasi'

    catatan = fields.Text(string='Catatan',required=True)

    kinerja_skp_bulanan_id = fields.Many2one(
        string='Target Bulanan',
        comodel_name="kinerja.skp.bulanan"
    )
    @api.one
    def tolak_verifikasi(self):
        kinerja_skp_bulanan = self.kinerja_skp_bulanan_id
        kinerja_skp_bulanan.catatan_verifikatur = self.catatan
        kinerja_skp_bulanan.set_tolak_verifikasi()