# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class ResPartner(models.Model):
    _inherit = 'res.partner'
    periode_tahun = fields.Char(string='Periode Tahun', size=4,default = lambda *args: time.strftime('%Y'))
    jumlah_kinerja_skp_tahunan = fields.Integer(string='# SKP Tahunan', compute='_get_kinerja_skp', readonly=True)


    # kinerja process
    @api.one
    def generate_kinerja_skp_tahunan(self):
        print "generate_kinerja_skp_tahunan"
        if not self.jabatan_id:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Jabatan Pegawai Belum Dilengkapi.'))
        if not self.user_id:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Kepegawaian Belum Diaktivasi.'))

        # delete if exist
        tahun = self.periode_tahun or time.strftime('%Y')
        list_ids = self.env['kinerja.skp.tahunan'].search([('partner_id', '=', self.id),
                                                            ('periode_tahun', '=', tahun),
                                                           ('jabatan_id', '=', self.jabatan_id.id),
                                                           ('uraian_tugas_jabatan_id', '!=', None),
                                                        ('state', '=', 'new')])
        if list_ids:
            for o in list_ids:
                o.set_cancel()
        pejabat_penilai_user_id = self.pejabat_penilai_partner_id.user_id.id
        atasan_pejabat_penilai_user_id = self.atasan_pejabat_penilai_partner_id.user_id.id
        verifikatur_user_id = self.company_id.verifikatur_user_id.id
        periode_tahun = self.periode_tahun;
        satuan_kuantitas_output = self.env['satuan.hitung'].search([], limit=1)
        currency_id = self.company_id and self.company_id.currency_id and self.company_id.currency_id.id
        print "satuan_kuantitas_output_id ",satuan_kuantitas_output
        if not self.jabatan_id.uraian_tugas_jabatan_ids:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Uraian tugas belum didefinisikan.'))
        for uraian_tugas in self.jabatan_id.uraian_tugas_jabatan_ids:
            kinerja_skp_tahunan = {}
            kinerja_skp_tahunan.update({
                'user_id': self.user_id.id,
                'company_id': self.company_id.id,
                'name': uraian_tugas.name,
                'tipe': 'sotk',
                'periode_tahun': periode_tahun,
                'pejabat_penilai_user_id': pejabat_penilai_user_id or False,
                'atasan_pejabat_penilai_user_id': atasan_pejabat_penilai_user_id or False,
                'verifikatur_user_id': verifikatur_user_id or False,
                'currency_id': currency_id,
                'active': True,
                'target_satuan_kuantitas_output' : satuan_kuantitas_output.id,
                'target_jumlah_kuantitas_output' : 0,
                'target_kualitas' : 100,
                'partner_id' : self.id,
                'jabatan_id': self.jabatan_id.id,
                'uraian_tugas_jabatan_id' : uraian_tugas.id,
                'state':'new'
            })
            print kinerja_skp_tahunan
            target_kinerja_id = self.env['kinerja.skp.tahunan'].create(kinerja_skp_tahunan)
            print 'done -> ',target_kinerja_id

    @api.multi
    def _get_kinerja_skp(self):
        for partner in self:
            tahun = partner.periode_tahun or  time.strftime('%Y')
            skp_tahunan_ids = self.env['kinerja.skp.tahunan'].search([('partner_id', '=', partner.id),
                                                                      ('periode_tahun', '=', tahun)])

            partner.update({
                'jumlah_kinerja_skp_tahunan': len(skp_tahunan_ids),
            })