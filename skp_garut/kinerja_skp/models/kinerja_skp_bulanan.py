# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

import threading


from odoo import api, fields, models, tools, _
from odoo.exceptions import ValidationError
import kinerja_skp_constant
from odoo.addons import decimal_precision as dp
import kinerja_skp_constant


class KinerjaSKPBulanan(models.Model):
    _name = 'kinerja.skp.bulanan'
    _description = 'Kinerja SKP Bulanan'
    _inherit = ['mail.thread', 'ir.needaction_mixin']

    name = fields.Char(
        size=500,
        required=True,
        string='Nama Kegiatan',
        readonly=True
    )
    kinerja_skp_tahunan_id = fields.Many2one(
        string='Target Tahunan',
        comodel_name="kinerja.skp.tahunan"
    )
    status_kinerja_tahunan = fields.Char( string='Status Kinerja Tahunan', size=25,default='draft')
    periode_bulan = fields.Selection(kinerja_skp_constant.PERIODE_BULAN, string='Periode Bulan',readonly=True)
    kode = fields.Char(string='Kode Kinerja', size=25, readonly=True)
    kode_instansi = fields.Char(string='Kode OPD', size=2, readonly=True)
    kode_program = fields.Char(string='Kode Program', size=3, readonly=True)
    kode_kegiatan = fields.Char(string='Kode Kegiatan', size=2, readonly=True)
    state = fields.Selection(kinerja_skp_constant.STATUS_KINERJA_SKP_BULANAN, string='Status', required=True, default='draft',readonly=True, track_visibility='onchange')
    catatan = fields.Text(string='Catatan', states={'draft': [('readonly', False)], 'new': [('readonly', False)]}, track_visibility='onchange')
    catatan_pejabat_penilai = fields.Text(string='Catatan Dari Penilai', track_visibility='onchange')
    # catatan_atasan_pejabat_penilai = fields.Text(string='Catatan Dari Atasan Penilai', track_visibility='onchange')
    catatan_verifikatur = fields.Text(string='Catatan Dari Verifikatur', track_visibility='onchange')
    satuan_lama_kegiatan = fields.Selection([('bulan', 'Bulan')], string='Satuan Waktu Lama Kegiatan', default='bulan',readonly=True)
    tipe = fields.Selection(kinerja_skp_constant.TIPE_KINERJA_SKP, string='Jenis Kegiatan', required=True,readonly=True)
    kategori = fields.Selection(kinerja_skp_constant.KATEGORI_KINERJA_SKP, string='Kategori', readonly=True)
    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True, readonly=True, default = lambda *args: time.strftime('%Y'))
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', default=lambda self: self.env.user)
    pejabat_penilai_user_id = fields.Many2one('res.users', 'Pejabat Penilai', )
    atasan_pejabat_penilai_user_id = fields.Many2one('res.users', 'Atasan Pejabat Penilai', )
    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur', )
    jumlah_revisi = fields.Integer(string='Jumlah Revisi', readonly=True)
    jumlah_pengajuan_verifikasi = fields.Integer(string='Jumlah Pengajuan Verifikasi', readonly=True)
    tanggal_awal_kegiatan = fields.Date(string='Tanggal Awal Kegiatan',  copy=False, readonly=True,
                                        states={'draft': [('readonly', False)], 'new': [('readonly', False)]})
    active = fields.Boolean(string='Active',default=False)
    sequence = fields.Integer(string='Urutan Kegiatan', help="Urutan Kegiatan", readonly=True,
                              states={'draft': [('readonly', False)], 'new': [('readonly', False)]})
    nilai_akhir = fields.Float(string='Nilai', readonly=True, track_visibility='onchange')
    nilai_sementara = fields.Float(string='Nilai Sementara', readonly=True)
    jumlah_perhitungan = fields.Float(string='Jumlah Perhitungan', readonly=True)
    partner_id = fields.Many2one(related='user_id.partner_id', string="Data Pegawai", store=True)
    tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    jabatan_id = fields.Many2one('jabatan', string="Jabatan", readonly=True, states={'draft': [('readonly', False)]})
    uraian_tugas_jabatan_id = fields.Many2one('uraian.tugas.jabatan', string="Uraian Tugas", readonly=True,
                                              states={'draft': [('readonly', False)]})
    #is_kepala_instansi = fields.Boolean(related='partner_id.is_kepala_instansi', string='Kepala Instansi', store=True)
    company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI)
    currency_id = fields.Many2one('res.currency', string='Currency')
    is_suggest = fields.Boolean('Tambahkan Koreski Penilaian')
    is_appeal = fields.Boolean('Tambahkan Koreski Banding')
    is_control = fields.Boolean('Verifikasi Penilaian')

    target_jumlah_kuantitas_output = fields.Float(string='Kuantitas Output', required=True, readonly=True,digits=dp.get_precision('no_digit'))
    target_satuan_kuantitas_output = fields.Many2one('satuan.hitung', string='Jenis Kuantitas Output', required=True,readonly=True)
    target_angka_kredit = fields.Float(string='Angka Kredit', readonly=True)
    target_kualitas = fields.Float(string='Kualitas', required=True, readonly=True)
    target_waktu = fields.Integer(string='Waktu', required=True, readonly=True,digits=dp.get_precision('no_digit'))
    target_satuan_waktu = fields.Selection([('hari', 'Hari')], string='Satuan Waktu', default='hari', required=False, readonly=True,
                                           states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]})
    target_biaya = fields.Float(string='Biaya', readonly=True)
    realisasi_jumlah_kuantitas_output = fields.Float(string='Kuantitas Output', readonly=True,
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)],'propose': [('readonly', False)]},digits=dp.get_precision('no_digit')
                                        , track_visibility='onchange')
    realisasi_satuan_kuantitas_output = fields.Many2one('satuan.hitung', string='Jenis Kuantitas Output', readonly=True,
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)],'propose': [('readonly', False)]}
                                        , track_visibility='onchange')
    realisasi_angka_kredit = fields.Float(string='Angka Kredit', readonly=True,
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)],'propose': [('readonly', False)]}
                                          , track_visibility='onchange')
    realisasi_kualitas = fields.Float(string='Kualitas', readonly=True,
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)],'propose': [('readonly', False)]}
                                      , track_visibility='onchange')
    realisasi_waktu = fields.Integer(string='Waktu', readonly=True,
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)],'propose': [('readonly', False)]},digits=dp.get_precision('no_digit')
                                     , track_visibility='onchange')
    realisasi_satuan_waktu = fields.Selection([('hari', 'Hari')], string='Satuan Waktu', default='hari', track_visibility='onchange')
    realisasi_biaya = fields.Float(string='Biaya', readonly=True,
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)],'propose': [('readonly', False)]}
                                   , track_visibility='onchange')

    is_perhitungan_menggunakan_target = fields.Boolean('Perhitungan Menggunakan Target',
                                                 help="Pengakuan perhitungan berdasar target, Bukan Realisasi")

    is_target_realisasi_sama = fields.Boolean('Target dan Realisasi sama', default=False)
    is_biaya_sama = fields.Boolean('Target dan Realisasi Biaya sama', default=False)
    use_target_for_calculation = fields.Boolean('Gunakan Target untuk penilaian', default=False)
    # 'biaya_verifikasi_notsame': fields.boolean('Status Verifikasi Biaya', help="Realisasi Tidak Sama Target")

    @api.one
    def set_draft(self):
        self.state = 'draft'

    @api.one
    def set_realisasi(self):
        self.state = 'realisasi'

    @api.one
    def set_cancelled(self):
        self.state = 'cancelled'
        self.active = False

    @api.one
    def set_closed(self):
        self.state = 'closed'
        self.active = False

    @api.one
    def set_propose(self):
        self.state = 'propose'

    @api.multi
    def set_evaluated(self):
        for skp_bulanan in self:
            skp_bulanan.state = 'evaluated'
            if skp_bulanan.target_biaya == skp_bulanan.realisasi_biaya:
                skp_bulanan.is_biaya_sama = True
            if skp_bulanan.target_jumlah_kuantitas_output == skp_bulanan.realisasi_jumlah_kuantitas_output\
                and skp_bulanan.target_kualitas == skp_bulanan.realisasi_kualitas\
                and skp_bulanan.target_waktu == skp_bulanan.realisasi_waktu:
                skp_bulanan.is_target_realisasi_sama = True

    @api.one
    def do_task_poin_calculation(self):

        update_poin = self.prepare_task_poin_calculation()
        print 'update poin ',update_poin
        if update_poin:
            self.write(update_poin[0])
        return True

    # def do_task_poin_calculation_temporary(self, cr, uid, ids, context=None):
    #     for task_id in ids:
    #         update_poin = self.prepare_task_poin_calculation(cr, uid, [task_id], context=context)
    #         if update_poin:
    #             nilai_sementara = update_poin.get('nilai_akhir', 0)
    #             self.write(cr, uid, [task_id], {
    #                 'nilai_sementara': nilai_sementara}
    #                        , context)
    #     return True
    @api.one
    def prepare_task_poin_calculation(self):

        # lookup_nilai_pool = self.env['acuan.penilaian']
        task_obj = self
        if task_obj:
            vals = {}
            # close task...
            nilai_akhir = 0
            jumlah_perhitungan = 0
            try:
                konfigurasi_skp_pool = self.env['konfigurasi.skp']
                pengali_waktu = 1.76
                pengali_biaya = 1.76
                efektifitas_biaya = 1
                efektifitas_waktu = 1
                pengali_waktu_ids = konfigurasi_skp_pool.search(
                    [('kode', '=', 'x_waktu'), ('active', '=', True), ('tipe', '=', 'nilai')])
                if pengali_waktu_ids:
                    pengali_waktu = pengali_waktu_ids[0].nilai_float
                pengali_biaya_ids = konfigurasi_skp_pool.search(
                    [('kode', '=', 'x_biaya'), ('active', '=', True), ('tipe', '=', 'nilai')])
                if pengali_biaya_ids:
                    pengali_biaya = pengali_biaya_ids[0].nilai_float
                efektifitas_biaya_ids = konfigurasi_skp_pool.search(
                    [('kode', '=', 'x_std_b'), ('active', '=', True), ('tipe', '=', 'nilai')])
                if efektifitas_biaya_ids:
                    efektifitas_biaya = efektifitas_biaya_ids[0].nilai_integer
                efektifitas_waktu_ids = konfigurasi_skp_pool.search(
                    [('kode', '=', 'x_std_w'), ('active', '=', True), ('tipe', '=', 'nilai')])
                if efektifitas_waktu_ids:
                    efektifitas_waktu = efektifitas_waktu_ids[0].nilai_integer
            except:
                raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena User Konfigurasi Penilaian belum dibuat, Silahkan Hubungi admin.'))

            employee = task_obj.partner_id
            if not employee:
                raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena User Login Belum Dikaitkan Dengan Data Pegawai.'))
            else:
                if not task_obj.tipe_jabatan:
                    raise ValidationError(_('Jenis Jabatan Pegawai Belum Diisi, Harap Dilengkapi Terlebih Dahulu Di Data Pegawai, Atau Data Jabatan.'))
            if task_obj:
                # validator Project
                if not task_obj.kinerja_skp_tahunan_id:
                    raise ValidationError(
                        _('Realisasi SKP Tidak Bisa Dinilai, Karena Kegiatan Ini Tidak Memiliki Target Tahunan'))

                if task_obj.kinerja_skp_tahunan_id:
                    if task_obj.status_kinerja_tahunan not in ('confirm', 'closed'):
                        raise ValidationError(_('Realisasi SKP Tidak Bisa Dinilai, Karena Target Tahunan Belum Diterima'))

                    # (target/realisasi)*100
                    # =((1.76*I16-O16)/I16)*100
                    # =(((2.24*J16-P16)/J16)*100)
                    job_type = task_obj.tipe_jabatan
                    pembagi = 0
                    a = b = c = d = e = 0
                    if job_type in ('struktural', 'jft', 'jfu'):
                        # kuantitas
                        if task_obj.target_jumlah_kuantitas_output != 0:
                            x = float(self.get_value_realisasi_or_target(task_obj.target_jumlah_kuantitas_output,
                                                                         task_obj.realisasi_jumlah_kuantitas_output,
                                                                         task_obj.use_target_for_calculation)
                                      )
                            y = float(task_obj.target_jumlah_kuantitas_output)
                            a = (x / y) * 100
                            if a > 100:
                                a = 100
                            pembagi += 1
                        elif task_obj.target_jumlah_kuantitas_output == 0 and task_obj.realisasi_jumlah_kuantitas_output > 0:
                            a = 100
                            pembagi += 1
                        elif task_obj.target_jumlah_kuantitas_output == 0 and task_obj.realisasi_jumlah_kuantitas_output == 0:
                            a = 0
                            pembagi += 1
                        # kualitas
                        if task_obj.target_kualitas != 0:
                            b = (float(self.get_value_realisasi_or_target(task_obj.target_kualitas,
                                                                          task_obj.realisasi_kualitas,
                                                                          task_obj.use_target_for_calculation)
                                       / task_obj.target_kualitas)) * 100
                            if b > 100:
                                b = 100
                            pembagi += 1
                        elif task_obj.target_kualitas == 0 and task_obj.realisasi_kualitas > 0:
                            b = 100
                            pembagi += 1
                        elif task_obj.target_kualitas == 0 and task_obj.realisasi_kualitas == 0:
                            b = 0
                            pembagi += 1
                        # waktu
                        if task_obj.target_waktu != 0:
                            c = float(0)
                            x = float(self.get_value_realisasi_or_target(task_obj.target_waktu,
                                                                         task_obj.realisasi_waktu,
                                                                         task_obj.use_target_for_calculation))
                            y = float(task_obj.target_waktu)
                            if efektifitas_waktu == 1:
                                x_efektifitas = 100 - ((x / y) * 100)

                                if x_efektifitas <= 24.0:  # x_efektifitas != 0.0 and
                                    c = ((pengali_waktu * y - x) / y) * 100
                                if x_efektifitas > 24.0:
                                    c = ((pengali_waktu * y - x) / y) * 100
                                    c = 76 - (c - 100)
                            else:
                                c = (x / y) * 100
                            if c > 100:
                                c = 100
                            pembagi += 1
                        elif task_obj.target_waktu == 0 and task_obj.realisasi_waktu > 0:
                            c = 100
                            pembagi += 1
                        elif task_obj.target_waktu == 0 and task_obj.realisasi_waktu == 0:
                            c = 0
                            pembagi += 1

                    if job_type in ('struktural'):
                        if task_obj.target_biaya != 0:
                            d = float(0)
                            x = float(self.get_value_realisasi_or_target(task_obj.target_biaya,
                                                                         task_obj.realisasi_biaya,
                                                                         task_obj.use_target_for_calculation))
                            y = float(task_obj.target_biaya)
                            if efektifitas_biaya == 1:
                                x_efektifitas = 100 - ((x / y) * 100)

                                if x_efektifitas <= 24.0:  # x_efektifitas != 0.0 and
                                    d = ((pengali_biaya * y - x) / y) * 100
                                if x_efektifitas > 24.0:
                                    d = ((pengali_biaya * y - x) / y) * 100
                                    d = 76 - (d - 100)
                            else:
                                d = (x / y) * 100
                            if d > 100:
                                d = 100
                            pembagi += 1
                        elif task_obj.target_biaya == 0 and task_obj.realisasi_biaya > 0:
                            d = 100
                            pembagi += 1

                    if job_type in ('jft'):
                        if task_obj.target_angka_kredit != 0:
                            x = float(self.get_value_realisasi_or_target(task_obj.target_angka_kredit,
                                                                         task_obj.realisasi_angka_kredit,
                                                                         task_obj.use_target_for_calculation))
                            y = float(task_obj.target_angka_kredit)
                            e = (x / y) * 100
                            if e > 100:
                                e = 100
                            pembagi += 1
                        elif task_obj.target_angka_kredit == 0 and task_obj.realisasi_angka_kredit > 0:
                            e = 100
                            pembagi += 1

                    # print " Calc : ", a, " ,", b, " ,", c, " ,", d, " ,", e , " = ", (a + b + c + d + e)," | pembagi : ",pembagi
                    if pembagi > 0:
                        jumlah_perhitungan = (a + b + c + d + e)
                        nilai_akhir = (jumlah_perhitungan / pembagi)
                        if nilai_akhir > 100:
                            nilai_akhir = 100

                            # end if
            update_poin = {
                'nilai_akhir': nilai_akhir,
               # 'indeks_nilai': self.get_value_poin(cr, uid, ids, nilai_akhir),
                'jumlah_perhitungan': jumlah_perhitungan,
            }
            return update_poin
        return False
    @api.one
    def set_tolak_penilaian(self):
        self.state = 'realisasi'
    @api.multi
    def action_tolak_penilaian(self):
        self.ensure_one()
        view_ref = self.env.ref('kinerja_skp.action_tolak_kinerja_bulanan_penilaian_popup_form_view')
        return {
            'name': _("Pengajuan Penilaian Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'kinerja.skp.bulanan.tolak.penilaian',
            'view_id': False,
            'context': self.env.context,
            'type': 'ir.actions.act_window',
            'target': 'new',
            'domain': '[]',
            'context': {
                'default_kinerja_skp_bulanan_id': self.id
            }
        }

    @api.multi
    def set_done(self):
        for skp_bulanan in self:
            skp_bulanan.state = 'done'
            skp_bulanan.do_task_poin_calculation()
            skp_bulanan.kinerja_skp_tahunan_id.update_progress_bulanan()


    @api.one
    def set_done_use_target(self):
        self.state = 'done'

    @api.one
    def set_tolak_verifikasi(self):
        self.state = 'propose'

    @api.multi
    def action_tolak_verifikasi(self):
        print 'action_tolak_verifikasi'
        self.ensure_one()
        view_ref = self.env.ref('kinerja_skp.action_tolak_kinerja_bulanan_verifikasi_popup_form_view')
        return {
            'name': _("Pengajuan Verifikasi Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'kinerja.skp.bulanan.tolak.verifikasi',
            'view_id': False,
            'context': self.env.context,
            'type': 'ir.actions.act_window',
            'target': 'new',
            'domain': '[]',
            'context': {
                'default_kinerja_skp_bulanan_id': self.id
            }
        }

    @api.one
    def set_recalculate(self):
        self.state = 'evaluated'
        self.kinerja_skp_tahunan_id.update_progress_bulanan()

    def get_value_realisasi_or_target(self, target,realisasi, use_target_for_calculation):
        if use_target_for_calculation :
           return target
        return realisasi