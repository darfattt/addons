# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class TugasTambahanKreatifitasThn(models.Model):
    _inherit = 'tugas.tambahan.kreatifitas.thn'

    @api.multi
    def action_done(self):
        super(TugasTambahanKreatifitasThn, self).action_done()
        for kinerja_skp in self:
            rekapitulasi_skp= self.env['rekapitulasi.skp.tahunan'].get_rekapitulasi_skp_tahunan(kinerja_skp.periode_tahun,
                                                                                                kinerja_skp.partner_id)
            self.hitung_rekapitulasi_tahunan(rekapitulasi_skp)

    @api.one
    def recalculate_point(self):
        super(TugasTambahanKreatifitasThn, self).recalculate_point()
        rekapitulasi_skp = self.env['rekapitulasi.skp.tahunan'].get_rekapitulasi_skp_tahunan(self.periode_tahun,
                                                                                 self.partner_id)
        self.hitung_rekapitulasi_tahunan(rekapitulasi_skp)

    @api.one
    def hitung_rekapitulasi_tahunan(self,rekapitulasi_skp):
        rekapitulasi_skp.perhitungan_rekapitulasi_tugas_tambahan_dan_kreatifitas();
