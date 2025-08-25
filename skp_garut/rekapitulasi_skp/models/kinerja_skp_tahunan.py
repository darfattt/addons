# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class KinerjaSKPTahunan(models.Model):
    _inherit = 'kinerja.skp.tahunan'

    @api.multi
    def set_done_in_realisasi(self):
        super(KinerjaSKPTahunan, self).set_done_in_realisasi()
        for kinerja_skp in self:
            rekapitulasi_skp= self.env['rekapitulasi.skp.tahunan'].get_rekapitulasi_skp_tahunan(kinerja_skp.periode_tahun,
                                                                                                kinerja_skp.partner_id)
            self.hitung_rekapitulasi_tahunan(rekapitulasi_skp)

    @api.one
    def set_recalculate_in_realisasi(self):
        super(KinerjaSKPTahunan, self).set_recalculate_in_realisasi()
        rekapitulasi_skp = self.env['rekapitulasi.skp.tahunan'].get_rekapitulasi_skp_tahunan(self.periode_tahun,
                                                                                 self.partner_id)
        self.hitung_rekapitulasi_tahunan(rekapitulasi_skp)

    @api.one
    def set_done_use_target_in_realisasi(self):
        super(KinerjaSKPTahunan, self).set_done_use_target_in_realisasi()
        rekapitulasi_skp = self.env['rekapitulasi.skp.tahunan'].get_rekapitulasi_skp_tahunan(self.periode_tahun,
                                                                                             self.partner_id)

        self.hitung_rekapitulasi_tahunan(rekapitulasi_skp)

    @api.one
    def hitung_rekapitulasi_tahunan(self,rekapitulasi_skp):
        rekapitulasi_skp.perhitungan_rekapitulasi_kinerja_skp();
