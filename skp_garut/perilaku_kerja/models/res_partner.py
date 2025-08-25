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

    jumlah_perilaku_kerja = fields.Integer(string='# Perilaku', compute='_get_jumlah_perilaku_kerja', readonly=True)


    # perilaku process
    @api.one
    def generate_perilaku_kerja(self):
        print "generate_perilaku_kerja"
        if not self.jabatan_id:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Jabatan Pegawai Belum Dilengkapi.'))
        if not self.user_id:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Kepegawaian Belum Diaktivasi.'))

        #delete if exist
        tahun = self.periode_tahun or time.strftime('%Y')
        list_ids = self.env['perilaku.kerja'].search([('partner_id', '=', self.id),
                                                                ('periode_tahun', '=', tahun),
                                                                ('state', '=', 'realisasi')])

        if list_ids:
            for o in list_ids :
                o.set_cancelled()

        list_exist_ids = self.env['perilaku.kerja'].search([('partner_id', '=', self.id),
                                                            ('periode_tahun', '=', tahun),
                                                            ('state', '!=', 'realisasi')])
        list_exist_month_ids=[]
        if list_exist_ids:
            for o in list_exist_ids:
                list_exist_month_ids.append(o.periode_bulan)
        print "list_exist_month_ids ",list_exist_month_ids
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
            perilaku_kerja_data = {}
            next_date = curr_date + relativedelta(months=+i)  # dateTime.RelativeDateTime(months=i)
            periode_bulan = next_date.strftime('%m')
            if periode_bulan in list_exist_month_ids:
                print periode_bulan," exist"
                continue
            perilaku_kerja_data.update({
                'user_id': self.user_id.id,
                'company_id': self.company_id.id,
                'name': '%s %s %s%s' % ('Perilaku Kerja',self.name,periode_tahun,periode_bulan),
                'periode_tahun': periode_tahun,
                'periode_bulan': periode_bulan,
                'pejabat_penilai_user_id': pejabat_penilai_user_id or False,
                'atasan_pejabat_penilai_user_id': atasan_pejabat_penilai_user_id or False,
                'verifikatur_user_id': verifikatur_user_id or False,
                'currency_id': currency_id,
                'active': True,
                'tipe_jabatan': self.tipe_jabatan,
                'partner_id' : self.id,
                'jabatan_id': self.jabatan_id.id,
                'state':'realisasi'
            })
            print perilaku_kerja_data
            perilaku_kerja_id = self.env['perilaku.kerja'].create(perilaku_kerja_data)
            print 'done'

    @api.multi
    def _get_jumlah_perilaku_kerja(self):
        print '_get_jumlah_perilaku_kerja'
        for partner in self:
            tahun = partner.periode_tahun or time.strftime('%Y')
            perilaku_kerja_ids = self.env['perilaku.kerja'].search([('partner_id', '=', partner.id),
                                                                      ('periode_tahun', '=', tahun)])

            print 'perilaku_kerja_ids ',perilaku_kerja_ids
            partner.update({
                'jumlah_perilaku_kerja': len(perilaku_kerja_ids),
            })