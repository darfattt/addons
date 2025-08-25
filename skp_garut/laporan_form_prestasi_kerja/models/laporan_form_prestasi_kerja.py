# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class LaporanFormPrestasiKerja(models.TransientModel):
    _name = "laporan.form.prestasi.kerja"

    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True,
                                default=lambda *args: time.strftime('%Y'))
    periode_awal_pembuatan = fields.Date('Periode Awal Pembuatan', required=True)
    periode_akhir_pembuatan = fields.Date('Periode Akhir Pembuatan', required=True)
    tanggal_pembuatan = fields.Date('Tanggal Pembuatan', required=True)
    tanggal_diterima = fields.Date('Tanggal Diterima', required=True)
    tanggal_diterima_atasan_pejabat_penilai = fields.Date('Tanggal Diterima Atasan Pejabat Penilai', required=True)
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', required=True,
                              default=lambda self: self.get_user_id())

    def get_user_id(self):
        res = self.env.user
        if res.has_group('kinerja_skp.group_prestasi_kerja_verifikatur'):
            res = False
        return res

    @api.multi
    def print_report(self):
        datas = {'ids': self.env.context.get('active_ids', [])}
        res = self.read(['periode_tahun', 'periode_awal_pembuatan', 'periode_akhir_pembuatan', 'tanggal_pembuatan', 'tanggal_diterima', 'tanggal_diterima_atasan_pejabat_penilai', 'user_id'])
        res = res and res[0] or {}
        datas['form'] = res
        if self.periode_tahun and self.user_id:
            ids = []
            rekapitulasi_skp_tahunan_pool = self.env['rekapitulasi.skp.tahunan']
            rekapitulasi_skp_tahunan_id = rekapitulasi_skp_tahunan_pool.search(
                [('periode_tahun', '=', self.periode_tahun),
                 ('user_id', '=', self.user_id.id)])
            if not rekapitulasi_skp_tahunan_id:
                raise ValidationError(_('Data Tidak Ditemukan.'))

            res['user_id'] = res['user_id'][0]
            res['rekapitulasi_skp_tahunan_id'] = rekapitulasi_skp_tahunan_id[0].id
            datas['form'] = res

            return self.env['report'].get_action(self, 'laporan_form_prestasi_kerja.template_laporan_form',
                                              data=datas)
        else:
            raise ValidationError(_('Lengkapi semua data di dalam form.'))
