# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import api, fields, models, tools


class PerilakuKerjaTolakPenilaian(models.TransientModel):
    _name = 'perilaku.kerja.tolak.penilaian'

    catatan = fields.Text(string='Catatan',required=True)

    perilaku_kerja_id = fields.Many2one(
        string='Perilaku Kerja',
        comodel_name="perilaku.kerja"
    )
    @api.one
    def tolak_penilaian(self):
        perilaku_kerja = self.perilaku_kerja_id
        perilaku_kerja.catatan_pejabat_penilai = self.catatan
        perilaku_kerja.set_tolak_penilaian()


class PerilakuKerjaTolakVerifikasi(models.TransientModel):
    _name = 'perilaku.kerja.tolak.verifikasi'

    catatan = fields.Text(string='Catatan',required=True)

    perilaku_kerja_id = fields.Many2one(
        string='Perilaku Kerja',
        comodel_name="perilaku.kerja"
    )
    @api.one
    def tolak_verifikasi(self):
        perilaku_kerja = self.perilaku_kerja_id
        perilaku_kerja.catatan_verifikatur = self.catatan
        perilaku_kerja.set_tolak_verifikasi()