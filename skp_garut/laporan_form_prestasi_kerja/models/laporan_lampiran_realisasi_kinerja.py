# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class LaporanLampiranRealisasiKinerja(models.TransientModel):
    _name = "laporan.lampiran.realisasi.kinerja"

    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True,
                                default=lambda *args: time.strftime('%Y'))
    tanggal_pembuatan_target = fields.Date('Tanggal Pembuatan Target', required=True)
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', required=True,
                              default=lambda self: self.get_user_id())
    # jabatan_id = fields.Many2one('riwayat.jabatan', 'Jabatan', required=True,
    #                              # domain=lambda self: self.get_domain_jabatan()
    #                              )
    jabatan_id = fields.Many2one('jabatan', 'Jabatan', required=True, default=[],
                                 # domain=lambda self: self.get_domain_jabatan()
                                 )
    lokasi = fields.Char('Lokasi', size=28, required=True, default='Garut')

    def get_user_id(self):
        res = self.env.user
        if res.has_group('kinerja_skp.group_prestasi_kerja_verifikatur'):
            res = False
        return res

    # def get_domain_jabatan(self):
    #     print "get domain jabatan self = ", self
    #     res = []
    #     jabatan_ids = []
    #     if self.user_id:
    #         # if self.user_id.has_group('kinerja_skp.group_prestasi_kerja_verifikatur'):
    #         riwayat_jabatan_pool = self.env['riwayat.jabatan']
    #         riwayat_jabatan_obj = riwayat_jabatan_pool.search([('partner_id', '=', self.user_id.partner_id.id)])
    #         for riwayat in riwayat_jabatan_obj:
    #             if not riwayat.jabatan_id in jabatan_ids:
    #                 jabatan_ids.append(riwayat.jabatan_id.id)
    #         res = [('id', 'in', jabatan_ids)]
    #     print "get domain jabatan = ", res
    #     return res

    @api.onchange('user_id')
    def onchange_user_id(self):
        res = {'domain': {'jabatan_id': []}}
        jabatan_ids = []
        if self.user_id:
            # res = {'domain': {'jabatan_id': [('partner_id', '=', self.user_id.partner_id.id)]}}
            riwayat_jabatan_pool = self.env['riwayat.jabatan']
            riwayat_jabatan_obj = riwayat_jabatan_pool.search([('partner_id', '=', self.user_id.partner_id.id)])
            for riwayat in riwayat_jabatan_obj:
                if not riwayat.jabatan_id in jabatan_ids:
                    jabatan_ids.append(riwayat.jabatan_id.id)
            res = {'domain': {'jabatan_id': [('id', 'in', jabatan_ids)]}, 'value': {'jabatan_id': jabatan_ids[0]}}
        # print "onchange user id = ", res
        return res

    @api.multi
    def print_report(self):
        datas = {'ids': self.env.context.get('active_ids', [])}
        res = self.read(['periode_tahun', 'tanggal_pembuatan_target', 'user_id', 'jabatan_id', 'lokasi'])
        res = res and res[0] or {}
        datas['form'] = res
        if self.periode_tahun and self.user_id and self.jabatan_id:
            ids = []
            kinerja_skp_tahunan_pool = self.env['kinerja.skp.tahunan']
            kinerja_skp_tahunan_ids = kinerja_skp_tahunan_pool.search([('periode_tahun', '=', self.periode_tahun),
                                                                       ('user_id', '=', self.user_id.id),
                                                                       ('jabatan_id', '=', self.jabatan_id.id)])
            if not kinerja_skp_tahunan_ids:
                raise ValidationError(_('Data Tidak Ditemukan.'))

            rekapitulasi_skp_tahunan_pool = self.env['rekapitulasi.skp.tahunan']
            rekapitulasi_skp_tahunan_id = rekapitulasi_skp_tahunan_pool.search([('periode_tahun', '=', self.periode_tahun),
                                                                                ('user_id', '=', self.user_id.id)])
            if not rekapitulasi_skp_tahunan_id:
                raise ValidationError(_('Data Tidak Ditemukan.'))
            if not rekapitulasi_skp_tahunan_id.riwayat_ids :
                raise ValidationError(_('Data Tidak Ditemukan.'))
            riwayat_rekapitulasi_skp_tahunan_id = None
            for riwayat_obj in rekapitulasi_skp_tahunan_id.riwayat_ids:
                if riwayat_obj.jabatan_id.id == res['jabatan_id'][0] :
                    print 'found ' ,riwayat_obj
                    riwayat_rekapitulasi_skp_tahunan_id = riwayat_obj.id
            res['user_id'] = res['user_id'][0]
            res['jabatan_id'] = res['jabatan_id'][0]
            for record in kinerja_skp_tahunan_ids:
                ids.append(record.id)
            res['rekapitulasi_skp_tahunan_id'] = rekapitulasi_skp_tahunan_id[0].id
            res['kinerja_skp_tahunan_ids'] = ids
            res['riwayat_rekapitulasi_skp_tahunan_id'] = riwayat_rekapitulasi_skp_tahunan_id
            datas['form'] = res

            return self.env['report'].get_action(self, 'laporan_form_prestasi_kerja.template_lampiran',
                                              data=datas)
        else:
            raise ValidationError(_('Lengkapi semua data di dalam form.'))
