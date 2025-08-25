# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class PerilakuKerja(models.Model):
    _inherit = 'perilaku.kerja'

    @api.multi
    def set_done(self):
        super(PerilakuKerja, self).set_done()
        for skp_bulanan in self:
            skp_bulanan.hitung_rekapitulasi_bulanan()
            skp_bulanan.hitung_rekapitulasi_tahunan()

    @api.one
    def set_recalculate(self):
        super(PerilakuKerja, self).set_recalculate()
        self.hitung_rekapitulasi_bulanan()
        self.hitung_rekapitulasi_tahunan()

    @api.one
    def set_done_use_target(self):
        super(PerilakuKerja, self).set_done_use_target()

        self.hitung_rekapitulasi_bulanan()
        self.hitung_rekapitulasi_tahunan()



    @api.one
    def hitung_rekapitulasi_bulanan(self):
        print 'hitung_rekapitulasi_bulanan....'
        rekapitulasi_skp = self.env['rekapitulasi.skp'].get_rekapitulasi_skp(self.periode_tahun,
                                                                             self.periode_bulan,
                                                                             self.partner_id)
        rekapitulasi_skp.perhitungan_rekapitulasi_perilaku_kerja();

    @api.one
    def hitung_rekapitulasi_tahunan(self):
        print 'hitung_rekapitulasi_tahunan....'
        rekapitulasi_skp_tahunan = self.env['rekapitulasi.skp.tahunan'].get_rekapitulasi_skp_tahunan(self.periode_tahun,
                                                                             self.partner_id)
        rekapitulasi_skp_tahunan.perhitungan_rekapitulasi_perilaku_kerja();
