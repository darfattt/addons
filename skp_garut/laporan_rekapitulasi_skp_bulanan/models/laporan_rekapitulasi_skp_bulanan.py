# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class LaporanRekapitulasiSkpBulanan(models.TransientModel):
    _name = "laporan.rekapitulasi.skp.bulanan"

    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True,
                                default=lambda *args: time.strftime('%Y'))
    periode_bulan = fields.Selection(kinerja_skp_constant.PERIODE_BULAN, string='Periode Bulan', required=True)
    company_id = fields.Many2one('res.company', string=kinerja_skp_constant.KATEGORI_INSTANSI, required=True,
                                 default=lambda self: self.get_company_id())

    def get_company_id(self):
        if self.env.user.company_id:
            return self.env.user.company_id

    @api.multi
    def print_report(self):
        datas = {'ids': self.env.context.get('active_ids', [])}
        res = self.read(['periode_tahun', 'periode_bulan', 'company_id'])
        res = res and res[0] or {}
        datas['form'] = res
        if self.periode_tahun and self.periode_bulan and self.company_id:
            ids = []
            rekapitulasi_skp_pool = self.env['rekapitulasi.skp']
            rekapitulasi_skp_ids = rekapitulasi_skp_pool.search([('periode_tahun', '=', self.periode_tahun),
                                                                 ('periode_bulan', '=', self.periode_bulan),
                                                                 ('company_id', '=', self.company_id.id)])
            if not rekapitulasi_skp_ids:
                raise ValidationError(_('Data Tidak Ditemukan.'))

            res['company_id'] = res['company_id'][0]
            for record in rekapitulasi_skp_ids:
                ids.append(record.id)
            res['rekapitulasi_skp_ids'] = ids
            datas['form'] = res

            return self.env['report'].get_action(self, 'laporan_rekapitulasi_skp_bulanan.template_laporan', #_rekapitulasi_skp_bulanan
                                              data=datas)
        else:
            raise ValidationError(_('Lengkapi semua data di dalam form.'))
