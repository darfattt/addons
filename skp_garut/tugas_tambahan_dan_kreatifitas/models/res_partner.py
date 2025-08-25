# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from dateutil.relativedelta import relativedelta
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class ResPartner(models.Model):
    _inherit = 'res.partner'

    jumlah_tugas_tambahan_dan_kreatifitas = fields.Integer(string='# Tugas Tambahan Dan Kreatifitas', compute='_get_jumlah_tugas_tambahan_dan_kreatifitas', readonly=True)


    # tugas tambahan dan kreatifitas process
    @api.one
    def generate_tugas_tambahan_dan_kreatifitas(self):
        print "generate_tugas_tambahan_dan_kreatifitas"
        if not self.jabatan_id:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Jabatan Pegawai Belum Dilengkapi.'))
        if not self.user_id:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Kepegawaian Belum Diaktivasi.'))

        # delete if exist
        tahun = self.periode_tahun or time.strftime('%Y')
        list_ids = self.env['tugas.tambahan.dan.kreatifitas'].search([('partner_id', '=', self.id),
                                                                          ('periode_tahun', '=', tahun),
                                                                          ('state', '=', 'realisasi')])
        if list_ids:
            for o in list_ids:
                o.set_cancelled()

        list_exist_ids = self.env['tugas.tambahan.dan.kreatifitas'].search([('partner_id', '=', self.id),
                                                            ('periode_tahun', '=', tahun),
                                                            ('state', '!=', 'realisasi')])
        list_exist_month_ids = []
        if list_exist_ids:
            for o in list_exist_ids:
                list_exist_month_ids.append(o.periode_bulan)



        pejabat_penilai_user_id = self.pejabat_penilai_partner_id.user_id.id
        atasan_pejabat_penilai_user_id = self.atasan_pejabat_penilai_partner_id.user_id.id
        verifikatur_user_id = self.company_id.verifikatur_user_id.id
        periode_tahun = self.periode_tahun
        currency_id = self.company_id and self.company_id.currency_id and self.company_id.currency_id.id
        now = datetime.today()
        january = date(int(periode_tahun), 1, 1)
        curr_date = datetime.strptime(january.strftime('%Y-%m-%d'), '%Y-%m-%d')
        lama_kegiatan = 12
        for i in range(0, lama_kegiatan):
            tugas_tambahan_dan_kreatifitas_data = {}
            next_date = curr_date + relativedelta(months=+i)
            periode_bulan = next_date.strftime('%m')
            if  periode_bulan in list_exist_month_ids:
                continue
            tugas_tambahan_dan_kreatifitas_data.update({
                'user_id': self.user_id.id,
                'company_id': self.company_id.id,
                'name': '%s %s %s%s' % ('Tugas Tambahan Dan Kreatifitas', self.name, periode_tahun, periode_bulan),
                'periode_tahun': periode_tahun,
                'periode_bulan': periode_bulan,
                'pejabat_penilai_user_id': pejabat_penilai_user_id or False,
                'atasan_pejabat_penilai_user_id': atasan_pejabat_penilai_user_id or False,
                'verifikatur_user_id': verifikatur_user_id or False,
                'currency_id': currency_id,
                'active': True,
                'tipe_jabatan': self.tipe_jabatan,
                'partner_id': self.id,
                'jabatan_id': self.jabatan_id.id,
                'state': 'realisasi'
            })
            tugas_tambahan_dan_kreatifitas_id = self.env['tugas.tambahan.dan.kreatifitas'].create(tugas_tambahan_dan_kreatifitas_data)
            print 'done'

    @api.multi
    def _get_jumlah_tugas_tambahan_dan_kreatifitas(self):
        for partner in self:
            tahun = partner.periode_tahun or time.strftime('%Y')
            list_ids = self.env['tugas.tambahan.dan.kreatifitas'].search([('partner_id', '=', partner.id),
                                                                    ('periode_tahun', '=', tahun)])

            partner.update({
                'jumlah_tugas_tambahan_dan_kreatifitas': len(list_ids),
            })