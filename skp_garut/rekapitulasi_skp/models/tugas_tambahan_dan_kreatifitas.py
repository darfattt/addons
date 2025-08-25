# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class TugasTambahanDanKreatifitas(models.Model):
    _inherit = 'tugas.tambahan.dan.kreatifitas'

    def action_done(self):
        print 'action done recap';
        super(TugasTambahanDanKreatifitas, self).action_done()
        for tugas_tambahan_dan_kreatifitas in self:
            rekapitulasi_skp= self.env['rekapitulasi.skp'].get_rekapitulasi_skp(tugas_tambahan_dan_kreatifitas.periode_tahun,
                                                              tugas_tambahan_dan_kreatifitas.periode_bulan,
                                                              tugas_tambahan_dan_kreatifitas.partner_id)
            self.hitung_rekapitulasi_bulanan(rekapitulasi_skp)

    @api.one
    def set_recalculate(self):
        print 'set_recalculate recap';
        super(TugasTambahanDanKreatifitas, self).set_recalculate()
        rekapitulasi_skp = self.env['rekapitulasi.skp'].get_rekapitulasi_skp(self.periode_tahun,
                                                                                 self.periode_bulan,
                                                                                 self.partner_id)
        self.hitung_rekapitulasi_bulanan(rekapitulasi_skp)

    @api.one
    def hitung_rekapitulasi_bulanan(self,rekapitulasi_skp):
        rekapitulasi_skp.perhitungan_rekapitulasi_tugas_tambahan_dan_kreatifitas();
