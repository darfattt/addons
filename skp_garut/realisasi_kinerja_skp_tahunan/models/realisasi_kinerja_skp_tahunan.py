# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from dateutil.relativedelta import relativedelta
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.addons import decimal_precision as dp
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class KinerjaSKPTahunan(models.Model):
    _inherit = 'kinerja.skp.tahunan'

    state_realisasi = fields.Selection(kinerja_skp_constant.STATUS_REALISASI_SKP_TAHUNAN, string='Status', required=True,
                             default='draft', readonly=True, track_visibility='onchange')
    catatan_realisasi = fields.Text(string='Catatan', readonly=True)
    catatan_realisasi_pejabat_penilai = fields.Text(string='Catatan Dari Penilai', readonly=True)
    catatan_realisasi_verifikatur = fields.Text(string='Catatan Dari Verifikatur', readonly=True)
    realisasi_jumlah_kuantitas_output = fields.Float(string='Kuantitas Output', readonly=True,
                                                     digits=dp.get_precision('no_digit')
                                                     , track_visibility='onchange')
    realisasi_satuan_kuantitas_output = fields.Many2one('satuan.hitung', string='Jenis Kuantitas Output', readonly=True, track_visibility='onchange')
    realisasi_angka_kredit = fields.Float(string='Angka Kredit', readonly=True, track_visibility='onchange')
    realisasi_kualitas = fields.Float(string='Kualitas', readonly=True, track_visibility='onchange')
    realisasi_waktu = fields.Integer(string='Waktu', readonly=True, digits=dp.get_precision('no_digit')
                                     , track_visibility='onchange')
    realisasi_satuan_waktu = fields.Selection([('bulan', 'Bulan')], string='Satuan Waktu', default='bulan',
                                              track_visibility='onchange')
    realisasi_biaya = fields.Float(string='Biaya', readonly=True, track_visibility='onchange')
    is_target_realisasi_sama = fields.Boolean('Target dan Realisasi sama', default=False)
    is_biaya_sama = fields.Boolean('Target dan Realisasi Biaya sama', default=False)
    # is_suggest = fields.Boolean('Tambahkan Koreksi Penilaian')
    # is_appeal = fields.Boolean('Tambahkan Koreksi Banding')
    # is_control = fields.Boolean('Verifikasi Penilaian')
    use_target_for_calculation = fields.Boolean('Gunakan Target untuk penilaian', default=False)

    @api.one
    def set_confirm(self):
        res = super(KinerjaSKPTahunan, self).set_confirm()
        self.state_realisasi = 'realisasi'

    @api.one
    def set_draft_in_realisasi(self):
        self.state_realisasi = 'draft'

    @api.one
    def set_realisasi_in_realisasi(self):
        self.state_realisasi = 'realisasi'

    @api.one
    def set_cancelled_in_realisasi(self):
        self.state_realisasi = 'cancelled'
        # self.active = False

    @api.one
    def set_closed_in_realisasi(self):
        self.state_realisasi = 'closed'
        # self.active = False

    @api.one
    def set_propose_in_realisasi(self):
        self.state_realisasi = 'propose'

    @api.multi
    def set_evaluated_in_realisasi(self):
        for realisasi_skp_tahunan in self:
            realisasi_skp_tahunan.state_realisasi = 'evaluated'
            if realisasi_skp_tahunan.target_biaya == realisasi_skp_tahunan.realisasi_biaya:
                realisasi_skp_tahunan.is_biaya_sama = True
            if realisasi_skp_tahunan.target_jumlah_kuantitas_output == realisasi_skp_tahunan.realisasi_jumlah_kuantitas_output \
                    and realisasi_skp_tahunan.target_kualitas == realisasi_skp_tahunan.realisasi_kualitas \
                    and realisasi_skp_tahunan.target_waktu == realisasi_skp_tahunan.realisasi_waktu:
                realisasi_skp_tahunan.is_target_realisasi_sama = True

    @api.one
    def do_task_poin_calculation(self):
        update_poin = self.prepare_task_poin_calculation()
        print 'update poin ', update_poin
        if update_poin:
            self.write(update_poin[0])
        return True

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
                pengali_waktu_ids = konfigurasi_skp_pool.search([('kode', '=', 'x_waktu'), ('active', '=', True),('tipe', '=', 'nilai')])
                if pengali_waktu_ids:
                    pengali_waktu = pengali_waktu_ids[0].nilai_float
                pengali_biaya_ids = konfigurasi_skp_pool.search([('kode', '=', 'x_biaya'), ('active', '=', True), ('tipe', '=', 'nilai')])
                if pengali_biaya_ids:
                    pengali_biaya = pengali_biaya_ids[0].nilai_float
                efektifitas_biaya_ids = konfigurasi_skp_pool.search([('kode', '=', 'x_std_b'), ('active', '=', True), ('tipe', '=', 'nilai')])
                if efektifitas_biaya_ids:
                    efektifitas_biaya = efektifitas_biaya_ids[0].nilai_integer
                efektifitas_waktu_ids = konfigurasi_skp_pool.search([('kode', '=', 'x_std_w'), ('active', '=', True), ('tipe', '=', 'nilai')])
                if efektifitas_waktu_ids:
                    efektifitas_waktu = efektifitas_waktu_ids[0].nilai_integer
            except:
                raise ValidationError(_(
                    'Proses Tidak Dapat Dilanjutkan Karena User Konfigurasi Penilaian belum dibuat, Silahkan Hubungi admin.'))

            employee = task_obj.partner_id
            if not employee:
                raise ValidationError(
                    _('Proses Tidak Dapat Dilanjutkan Karena User Login Belum Dikaitkan Dengan Data Pegawai.'))
            else:
                if not task_obj.tipe_jabatan:
                    raise ValidationError(_(
                        'Jenis Jabatan Pegawai Belum Diisi, Harap Dilengkapi Terlebih Dahulu Di Data Pegawai, Atau Data Jabatan.'))


            if task_obj.state not in ('confirm', 'closed'):
                raise ValidationError(
                    _('Realisasi SKP Tidak Bisa Dinilai, Karena Target Tahunan Belum Diterima'))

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
                    c = 0
                    if y:
                        x_efektifitas = 100 - ((x / y) * 100)

                        if x_efektifitas <= 24.0:  # x_efektifitas != 0.0 and
                            c = ((pengali_waktu * y - x) / y) * 100
                        if x_efektifitas > 24.0:
                            c = ((pengali_waktu * y - x) / y) * 100
                            c = 76 - (c - 100)
                    #else:
                    #    c = (x / y) * 100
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
                    if task_obj.tipe in ('dipa_apbn', 'dpa_opd_biro', 'sotk'):  # untuk Pengeluaran
                        x_efektifitas = 100 - ((x / y) * 100)
                        if x_efektifitas <= 24.0:
                            d = ((pengali_biaya * y - x) / y) * 100
                        if x_efektifitas > 24.0:
                            d = ((pengali_biaya * y - x) / y) * 100
                            d = 76 - (d - 100)
                    else:  # untuk penerimaan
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

            update_poin = {
                'nilai_akhir': nilai_akhir,
                # 'indeks_nilai': self.get_value_poin(cr, uid, ids, nilai_akhir),
                'jumlah_perhitungan': jumlah_perhitungan,
            }
            return update_poin
        return False

    @api.one
    def set_tolak_penilaian_in_realisasi(self):
        self.state_realisasi = 'realisasi'

    @api.multi
    def action_tolak_penilaian_in_realisasi(self):
        self.ensure_one()
        view_ref = self.env.ref('realisasi_kinerja_skp_tahunan.action_tolak_penilaian_realisasi_popup_form_view')
        return {
            'name': _("Pengajuan Penilaian Realisasi Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'realisasi.kinerja.skp.tahunan.tolak.penilaian',
            'view_id': False,
            'context': self.env.context,
            'type': 'ir.actions.act_window',
            'target': 'new',
            'domain': '[]',
            'context': {
                'default_kinerja_skp_tahunan_id': self.id
            }
        }

    @api.multi
    def set_done_in_realisasi(self):
        for realisasi_skp_tahunan in self:
            realisasi_skp_tahunan.state_realisasi = 'done'
            realisasi_skp_tahunan.do_task_poin_calculation()
            realisasi_skp_tahunan.update_progress_bulanan()

    @api.one
    def set_done_use_target_in_realisasi(self):
        self.state_realisasi = 'done'

    @api.one
    def set_tolak_verifikasi_in_realisasi(self):
        self.state_realisasi = 'propose'

    @api.multi
    def action_tolak_verifikasi_in_realisasi(self):
        print 'action_tolak_verifikasi'
        self.ensure_one()
        view_ref = self.env.ref('realisasi_kinerja_skp_tahunan.action_tolak_verifikasi_realisasi_popup_form_view')
        return {
            'name': _("Pengajuan Verifikasi Realisasi Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'realisasi.kinerja.skp.tahunan.tolak.verifikasi',
            'view_id': False,
            'context': self.env.context,
            'type': 'ir.actions.act_window',
            'target': 'new',
            'domain': '[]',
            'context': {
                'default_kinerja_skp_tahunan_id': self.id
            }
        }

    @api.one
    def set_recalculate(self):
        self.state_realisasi = 'evaluated'
        self.update_progress_bulanan()

    def get_value_realisasi_or_target(self, target, realisasi, use_target_for_calculation):
        if use_target_for_calculation:
            return target
        return realisasi