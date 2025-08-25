# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class KinerjaSKPBulanan(models.Model):
    _inherit = 'kinerja.skp.bulanan'

    @api.multi
    def set_done(self):
        super(KinerjaSKPBulanan, self).set_done()
        for skp_bulanan in self:
            rekapitulasi_skp= self.env['rekapitulasi.skp'].get_rekapitulasi_skp(skp_bulanan.periode_tahun,
                                                              skp_bulanan.periode_bulan,
                                                              skp_bulanan.partner_id)
            self.hitung_rekapitulasi_bulanan(rekapitulasi_skp)

    @api.one
    def set_recalculate(self):
        super(KinerjaSKPBulanan, self).set_recalculate()
        rekapitulasi_skp = self.env['rekapitulasi.skp'].get_rekapitulasi_skp(self.periode_tahun,
                                                                                 self.periode_bulan,
                                                                                 self.partner_id)
        self.hitung_rekapitulasi_bulanan(rekapitulasi_skp)

    @api.one
    def set_done_use_target(self):
        super(KinerjaSKPBulanan, self).set_done_use_target()
        rekapitulasi_skp = self.env['rekapitulasi.skp'].get_rekapitulasi_skp(self.periode_tahun,
                                                                             self.periode_bulan,
                                                                             self.partner_id)
        self.hitung_rekapitulasi_bulanan(rekapitulasi_skp)

    @api.one
    def hitung_rekapitulasi_bulanan(self,rekapitulasi_skp):
        rekapitulasi_skp.perhitungan_rekapitulasi_kinerja_skp();
