# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from lxml import etree
from odoo import SUPERUSER_ID

from odoo import _, api, fields, models, SUPERUSER_ID
from odoo.exceptions import ValidationError
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class TugasTambahanKreatifitasThn(models.Model):
    _name = "tugas.tambahan.kreatifitas.thn"
    _description = "Tugas Tambahan Dan Kreatifitas Tahunan"
    _order = "periode_tahun"
    _inherit = ['mail.thread', 'ir.needaction_mixin']

    name = fields.Char(
        string='Periode Tugas Tambahan Dan Kreatifitas Tahunan',
        size=100,
        required=True,
    )
    active = fields.Boolean(string='Active', default=True)
    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True, readonly=True,
                                default=lambda *args: time.strftime('%Y'),
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]})
    state = fields.Selection(kinerja_skp_constant.STATUS_KINERJA_SKP_BULANAN, string='Status', required=True,
                             default='draft',
                             states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]},
                             track_visibility='onchange')

    catatan = fields.Text(string='Catatan', states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]}, track_visibility='onchange')
    catatan_pejabat_penilai = fields.Text(string='Catatan Dari Penilai', track_visibility='onchange')
    catatan_atasan_pejabat_penilai = fields.Text(string='Catatan Dari Atasan Penilai', track_visibility='onchange')
    catatan_verifikatur = fields.Text(string='Catatan Dari Verifikatur', track_visibility='onchange')

    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', default=lambda self: self.env.user)
    pejabat_penilai_user_id = fields.Many2one('res.users', 'Pejabat Penilai',
                                              default=lambda self: self.get_pejabat_penilai_user_id())
    atasan_pejabat_penilai_user_id = fields.Many2one('res.users', 'Atasan Pejabat Penilai',
                                                     default=lambda self: self.get_atasan_pejabat_penilai_user_id())
    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur',
                                          default=lambda self: self.get_verifikatur_user_id())

    is_suggest = fields.Boolean('Tambahkan Koreksi Penilaian')
    is_appeal = fields.Boolean('Tambahkan Koreksi Banding')
    is_control = fields.Boolean('Verifikasi Penilaian')

    company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI,default=lambda self: self.get_company_id())
    currency_id = fields.Many2one('res.currency', 'Currency')
    partner_id = fields.Many2one(related='user_id.partner_id', string="Data Pegawai", store=True)
    tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    jabatan_id = fields.Many2one(related='partner_id.jabatan_id', string="Jabatan", store=False)
    is_perhitungan_menggunakan_target = fields.Boolean(string='Perhitungan Menggunakan Target', default=False, help="Pengakuan perhitungan berdasar target, Bukan Realisasi")
    # is_kepala_instansi = fields.Boolean(related='partner_id.is_kepala_instansi', string='Kepala Instansi', store=True)

    jumlah_verifikasi = fields.Integer(string='Jumlah Pengajuan Verifikasi', readonly=True)
    nilai_akhir = fields.Float(string='Nilai', readonly=True, track_visibility='onchange')
    nilai_sementara = fields.Float(string='Nilai Sementara', readonly=True, track_visibility='onchange')
    jumlah_perhitungan = fields.Float(string='Jumlah Perhitungan', readonly=True)
    nilai_tambahan = fields.Float(string='Nilai Tambahan', readonly=True, track_visibility='onchange')
    nilai_kreatifitas = fields.Float(string='Nilai Kreatifitas', readonly=True, track_visibility='onchange')

    realisasi_tugas_tambahan = fields.Integer(string='Jumlah Tugas Tambahan', track_visibility='onchange')
    realisasi_uraian_tugas_tambahan = fields.Text(string='Uraian Tugas Tambahan', track_visibility='onchange')
    realisasi_rl_presiden_tugas_tambahan = fields.Boolean(string='Presiden', track_visibility='onchange')
    realisasi_rl_gubernur_tugas_tambahan = fields.Boolean(string='Gubernur', track_visibility='onchange')
    realisasi_rl_opd_tugas_tambahan = fields.Boolean(string='Kepala SKPD', track_visibility='onchange')
    realisasi_attach_tugas_tambahan = fields.Binary(string='SK/SP/ST')
    realisasi_nilai_kreatifitas = fields.Integer(string='Jumlah Kreatifitas', track_visibility='onchange')
    realisasi_uraian_kreatifitas = fields.Text(string='Uraian Kreatifitas', track_visibility='onchange')
    realisasi_attach_kreatifitas = fields.Binary(string='Bukti Pengakuan')
    realisasi_tupoksi_kreatifitas = fields.Boolean(string='Tupoksi', track_visibility='onchange')
    realisasi_rl_presiden_kreatifitas = fields.Boolean(string='Presiden', track_visibility='onchange')
    realisasi_rl_gubernur_kreatifitas = fields.Boolean(string='Gubernur', track_visibility='onchange')
    realisasi_rl_opd_kreatifitas = fields.Boolean(string='Kepala SKPD', track_visibility='onchange')

    @api.model
    def fields_view_get(self, view_id=None, view_type='form', toolbar=False, submenu=False):

        res = super(TugasTambahanKreatifitasThn, self).fields_view_get(view_id=view_id, view_type=view_type,
                                                                        toolbar=toolbar,
                                                                        submenu=submenu)
        # context = self._context
        # if view_type == 'form':
            # doc = etree.XML(res['arch'])
            # for t in doc.xpath("//form[@string='Tugas Tambahan Dan Kreatifitas Tahunan']"):
                # t.attrib['edit'] = 'false'
                # t.attrib['create'] = 'false'
            # res['arch'] = etree.tostring(doc)
        return res

    @api.multi
    def write(self, vals):
        if self.env.user.id != SUPERUSER_ID:
            if self.state in ('draft', 'realisasi', 'rejected_manager', 'cancelled'):
                if not self.get_auth_id('pegawai'):
                    return False
            if self.state in ('propose', 'rejected_bkd'):
                if not self.get_auth_id('pejabat_penilai'):
                    return False
            if self.state in ('appeal'):
                if not self.get_auth_id('atasan_pejabat_penilai'):
                    return False
            if self.state in ('evaluated', 'done'):
                if not self.get_auth_id('verifikatur'):
                    return False
        return super(TugasTambahanKreatifitasThn, self).write(vals)

    # get default value using lambda
    def get_pejabat_penilai_user_id(self):
        users_pool = self.env['res.users']
        pejabat_penilai_partner_id = self.env.user.partner_id.pejabat_penilai_partner_id
        if pejabat_penilai_partner_id:
            pejabat_penilai_user_ids = users_pool.search([('partner_id', '=', pejabat_penilai_partner_id.id)])
            if pejabat_penilai_user_ids:
                return pejabat_penilai_user_ids[0]
        return False

    def get_atasan_pejabat_penilai_user_id(self):
        users_pool = self.env['res.users']
        atasan_pejabat_penilai_partner_id = self.env.user.partner_id.atasan_pejabat_penilai_partner_id
        if atasan_pejabat_penilai_partner_id:
            atasan_pejabat_penilai_user_ids = users_pool.search(
                [('partner_id', '=', atasan_pejabat_penilai_partner_id.id)])
            if atasan_pejabat_penilai_user_ids:
                return atasan_pejabat_penilai_user_ids[0]
        return False

    def get_verifikatur_user_id(self):
        return self.env.user.company_id.verifikatur_user_id

    def get_company_id(self):
        return self.env.user.company_id

    # Verification auth
    @api.one
    def get_auth_id(self, user_type):
        # for task in self:
        if user_type == 'pegawai':
            if self.user_id and self.user_id.id != self.env.user.id:
                raise ValidationError('Anda Tidak Memiliki Privilege Untuk Proses Ini.')
        elif user_type == 'pejabat_penilai':
            if self.pejabat_penilai_user_id and self.pejabat_penilai_user_id.id != self.env.user.id:
                raise ValidationError('Anda Tidak Memiliki Privilege Untuk Proses Ini.')
        elif user_type == 'atasan_pejabat_penilai':
            if self.atasan_pejabat_penilai_user_id and self.atasan_pejabat_penilai_user_id.id != self.env.user.id:
                raise ValidationError('Anda Tidak Memiliki Privilege Untuk Proses Ini.')
        elif user_type == 'verifikatur':
            if self.verifikatur_user_id and self.verifikatur_user_id.id != self.env.user.id:
                raise ValidationError('Anda Tidak Memiliki Privilege Untuk Proses Ini.')
        else:
            return False
        return True

    def is_pegawai(self):
        return self.get_auth_id('pegawai')

    def is_pejabat_penilai(self):
        return self.get_auth_id('pejabat_penilai')

    def is_atasan_pejabat_penilai(self):
        return self.get_auth_id('atasan_pejabat_penilai')

    def is_verifikatur(self):
        return self.get_auth_id('verifikatur')

    def is_pegawai_or_verificatur(self):
        return self.get_auth_id('pegawai') or self.get_auth_id('verifikatur')

    # work flow function
    @api.one
    def set_draft(self):
        self.state = 'draft'

    @api.one
    def set_realisasi(self):
        self.state = 'realisasi'

    @api.one
    def set_propose(self):
        self.state = 'propose'

    @api.one
    def set_rejected_manager(self):
        self.state = 'rejected_manager'

    @api.one
    def set_appeal(self):
        self.state = 'appeal'

    @api.one
    def set_evaluated(self):
        self.state = 'evaluated'
        self.skp_summary_calculation(self.user_id, self.partner_id, self.periode_tahun)

    @api.one
    def set_rejected_bkd(self):
        self.state = 'rejected_bkd'

    @api.one
    def set_propose_to_close(self):
        self.state = 'propose_to_close'

    @api.one
    def set_closed(self):
        self.state = 'closed'

    @api.one
    def set_propose_to_review(self):
        self.state = 'propose_to_review'

    @api.one
    def set_done(self):
        self.state = 'done'
        self.skp_summary_calculation(self.user_id, self.partner_id, self.periode_tahun)

    @api.one
    def set_cancelled(self):
        self.state = 'cancelled'
        self.active = False

    @api.one
    def set_propose_rejected(self):
        self.state = 'realisasi'

    @api.one
    def set_evaluate_rejected(self):
        self.state = 'propose'

    # button action
    def action_realisasi(self):
        if self.is_pegawai():
            self.set_realisasi()

    def action_propose(self):
        if self.is_pegawai():
            self.set_propose()

    def action_appeal(self):
        if self.is_pegawai():
            self.set_appeal()

    def action_not_appeal(self):
        if self.is_pegawai():
            self.set_evaluated()

    def action_cancel_realisasi(self):
        if self.is_pegawai_or_verificatur():
            self.set_cancelled()

    def action_evaluated(self):
        if self.is_pejabat_penilai():
            self.set_evaluated()

    @api.multi
    def action_propose_rejected(self):
        self.ensure_one()
        if self.is_pejabat_penilai():
            form_view_id = self.env['ir.model.data'].get_object_reference('tugas_tambahan_dan_kreatifitas', 'tugas_tambahan_kreatifitas_thn_propose_rejected_popup_form_view')[1]
            result = {
                'name': _("Pengajuan Tugas Tambahan Dan Kreatifitas Tahunan Ditolak"),
                'view_mode': 'form',
                'view_id': form_view_id,
                'view_type': 'form',
                'res_model': 'tugas.tambahan.kreatifitas.thn.propose.rejected',
                'type': 'ir.actions.act_window',
                'nodestroy': True,
                'target': 'new',
                'domain': '[]',
                'context': {
                    'default_tugas_tambahan': self.realisasi_tugas_tambahan,
                    'default_uraian_tugas_tambahan': self.realisasi_uraian_tugas_tambahan,
                    'default_rl_opd_tugas_tambahan': self.realisasi_rl_opd_tugas_tambahan,
                    'default_rl_gubernur_tugas_tambahan': self.realisasi_rl_gubernur_tugas_tambahan,
                    'default_rl_presiden_tugas_tambahan': self.realisasi_rl_presiden_tugas_tambahan,
                    'default_nilai_kreatifitas': self.realisasi_nilai_kreatifitas,
                    'default_uraian_kreatifitas': self.realisasi_uraian_kreatifitas,
                    'default_tupoksi_kreatifitas': self.realisasi_tupoksi_kreatifitas,
                    'default_rl_opd_kreatifitas': self.realisasi_rl_opd_kreatifitas,
                    'default_rl_gubernur_kreatifitas': self.realisasi_rl_gubernur_kreatifitas,
                    'default_rl_presiden_kreatifitas': self.realisasi_rl_presiden_kreatifitas,
                    'default_is_suggest': True,
                    'default_tugas_tambahan_kreatifitas_thn_id': self.id
                }
            }
            return result

    # sama kaya action_evaluated
    def action_verify_revision(self):
        if self.is_pejabat_penilai():
            self.set_evaluated()

    def action_appeal_approve(self):
        if self.is_atasan_pejabat_penilai():
            self.set_evaluated()

    @api.multi
    def action_appeal_rejected(self):
        self.ensure_one()
        if self.is_atasan_pejabat_penilai():
            form_view_id = self.env['ir.model.data'].get_object_reference('tugas_tambahan_dan_kreatifitas', 'tugas_tambahan_kreatifitas_thn_appeal_rejected_popup_form_view')[1]
            result = {
                'name': _("Pengajuan Banding Tugas Tambahan Dan Kreatifitas Tahunan Ditolak"),
                'view_mode': 'form',
                'view_id': form_view_id,
                'view_type': 'form',
                'res_model': 'tugas.tambahan.kreatifitas.thn.appeal.rejected',
                'type': 'ir.actions.act_window',
                'nodestroy': True,
                'target': 'new',
                'domain': '[]',
                'context': {
                    # 'default_tugas_tambahan'              : self.suggest_tugas_tambahan,
                    # 'default_uraian_tugas_tambahan'       : self.suggest_uraian_tugas_tambahan,
                    # 'default_rl_opd_tugas_tambahan'       : self.suggest_rl_opd_tugas_tambahan,
                    # 'default_rl_gubernur_tugas_tambahan'  : self.suggest_rl_gubernur_tugas_tambahan,
                    # 'default_rl_presiden_tugas_tambahan'  : self.suggest_rl_presiden_tugas_tambahan,
                    # 'default_nilai_kreatifitas'           : self.suggest_nilai_kreatifitas,
                    # 'default_uraian_kreatifitas'          : self.suggest_uraian_kreatifitas,
                    # 'default_tupoksi_kreatifitas'         : self.suggest_tupoksi_kreatifitas,
                    # 'default_rl_opd_kreatifitas'          : self.suggest_rl_opd_kreatifitas,
                    # 'default_rl_gubernur_kreatifitas'     : self.suggest_rl_gubernur_kreatifitas,
                    # 'default_rl_presiden_kreatifitas'     : self.suggest_rl_presiden_kreatifitas,
                    'default_is_appeal': True,
                    'default_tugas_tambahan_kreatifitas_thn_id': self.id
                }
            }
            return result

    @api.multi
    def action_evaluate_rejected(self):
        self.ensure_one()
        if self.is_verifikatur():
            form_view_id = self.env['ir.model.data'].get_object_reference('tugas_tambahan_dan_kreatifitas', 'tugas_tambahan_kreatifitas_thn_evaluate_rejected_popup_form_view')[1]
            if self.jumlah_verifikasi >= 2:
                raise ValidationError('Hasil Verifikasi Tidak Dapat Ditolak, Karena Sudah Dilakukan Pengajuan Dan Verifikasi Sebanyak 2 Kali.')
            result = {
                'name': _("Verifikasi Ditolak"),
                'view_mode': 'form',
                'view_id': form_view_id,
                'view_type': 'form',
                'res_model': 'tugas.tambahan.kreatifitas.thn.evaluate.rejected',
                'type': 'ir.actions.act_window',
                'nodestroy': True,
                'target': 'new',
                'domain': '[]',
                'context': {
                    'default_jumlah_verifikasi': self.jumlah_verifikasi + 1,
                    'default_is_control': True,
                    'default_tugas_tambahan_kreatifitas_thn_id': self.id
                }
            }
            return result

    # @api.one
    def recalculate_point(self):
        if self.is_verifikatur():
            update_point = {
                'nilai_akhir': 0,
                'jumlah_perhitungan': 0,
                'nilai_tambahan': 0,
                'nilai_kreatifitas': 0,
                'is_perhitungan_menggunakan_target': False,
            }
            self.write(update_point)
            return self.set_evaluated()

    def action_done(self):
        if self.is_verifikatur():
            self.do_point_calculation()
            self.set_done()

    # Calculation
    # @api.one
    def do_point_calculation(self):
        """ BKD->Done (Keuangan) """
        update_point = self.prepare_point_calculation()
        if update_point:
            self.write(update_point[0])
        return True

    @api.one
    def prepare_point_calculation(self):
        """ BKD->Done (Keuangan) """
        lookup_nilai_pool = self.env['acuan.penilaian']
        nilai_tambahan = 0
        nilai_kreatifitas = 0
        final_nilai_tambahan = 0
        final_nilai_kreatifitas = 0

        pegawai = self.user_id and self.user_id.partner_id

        if not pegawai:
            raise ValidationError(
                'Proses Tidak Dapat Dilanjutkan Karena User Login Belum Dikaitkan Dengan Data Pegawai.')
        else:
            tipe_jabatan = pegawai.tipe_jabatan
            if not tipe_jabatan:
                raise ValidationError(
                    'Jenis Jabatan Pegawai Belum Diisi, Harap Dilengkapi Terlebih Dahulu Di Data Pegawai, Atau Data Jabatan.')

        if self.realisasi_tugas_tambahan >= 1:
            lookup_nilai_ids = lookup_nilai_pool.search([('kategori_nilai', '=', 'threshold'),
                                                        ('tipe', '=', 'tugas_tambahan'),
                                                        ('nilai_bawah', '<=', self.realisasi_tugas_tambahan),
                                                        ('nilai_atas', '>=', self.realisasi_tugas_tambahan)
                                                       ])
            try:
                if lookup_nilai_ids:
                    nilai_tambahan = lookup_nilai_ids[0].nilai_tunggal
                    final_nilai_tambahan = nilai_tambahan
            except:
                raise ValidationError(
                    'Konfigurasi Penilaian Tugas Tambahan Belum Di Atur, Silahkan Hubungi Admin Aplikasi.')

        if self.realisasi_nilai_kreatifitas >= 1:
            try:
                if self.realisasi_rl_opd_kreatifitas:
                    lookup_nilai_ids = lookup_nilai_pool.search([('kategori_kreatifitas', '=', 'kepalaopd'),
                                                                ('tipe', '=', 'kreatifitas')
                                                               ])
                    if lookup_nilai_ids:
                        lookup_nilai = lookup_nilai_ids[0]
                        nilai_kreatifitas = nilai_kreatifitas + lookup_nilai.nilai_tunggal
                elif self.realisasi_rl_gubernur_kreatifitas:
                    lookup_nilai_ids = lookup_nilai_pool.search([('kategori_kreatifitas', '=', 'gubernur'),
                                                                ('tipe', '=', 'kreatifitas')
                                                                ])
                    if lookup_nilai_ids :
                        lookup_nilai = lookup_nilai_ids[0]
                        nilai_kreatifitas = nilai_kreatifitas + lookup_nilai.nilai_tunggal
                elif self.realisasi_rl_presiden_kreatifitas:
                    lookup_nilai_ids = lookup_nilai_pool.search([('kategori_kreatifitas', '=', 'presiden'),
                                                                ('tipe', '=', 'kreatifitas')
                                                                ])
                    if lookup_nilai_ids:
                        lookup_nilai = lookup_nilai_ids[0]
                        nilai_kreatifitas = nilai_kreatifitas + lookup_nilai.nilai_tunggal
                final_nilai_kreatifitas = nilai_kreatifitas
            except:
                raise ValidationError(
                    'Konfigurasi Penilaian Perilaku Belum Di Atur, Silahkan Hubungi Admin Aplikasi.')
        jumlah_perhitungan = final_nilai_tambahan + final_nilai_kreatifitas
        nilai_akhir = jumlah_perhitungan
        update_point = {
            'nilai_akhir': nilai_akhir,
            'jumlah_perhitungan': jumlah_perhitungan,
            'nilai_tambahan': nilai_tambahan,
            'nilai_kreatifitas': nilai_kreatifitas,
        }
        return update_point

    def skp_summary_calculation(self, user_id, partner_id, periode_tahun):
        # sey_pool = self.env['skp.employee.yearly']
        # data_skp_summary = sey_pool._get_akumulasi_realisasi_skp_tambahan_per_bulan(user_id, partner_id, periode_tahun)
        # skp_yearly_ids = sey_pool.search([('partner_id', '=', partner_id.id),
        #                                   ('periode_tahun', '=', periode_tahun),
        #                                  ])
        # if not skp_yearly_ids:
        #     values = {
        #         'partner_id': partner_id.id,
        #         'user_id': user_id.id,
        #         'periode_tahun': periode_tahun,
        #     }
        #     new_skp_yearly_id = sey_pool.create(values)
        #     skp_yearly_ids.append(new_skp_yearly_id)
        #
        # if data_skp_summary and skp_yearly_ids:
        #     for skp_yearly_obj in sey_pool.browse(skp_yearly_ids):
        #         count_of_month = 1  # data_skp_summary['count_of_month']
        #         nilai_total = skp_yearly_obj.nilai_perilaku_percent + data_skp_summary['nilai_skp_tambahan_percent']
        #         indeks_nilai_total = sey_pool.get_indeks_nilai(nilai_total)
        #         if data_skp_summary:
        #             update_values = {
        #                 'fn_nilai_tambahan': data_skp_summary['fn_nilai_tambahan'],
        #                 'fn_nilai_kreatifitas': data_skp_summary['fn_nilai_kreatifitas'],
        #                 'nilai_skp': data_skp_summary['nilai_skp'],
        #                 'nilai_skp_tambahan': data_skp_summary['nilai_skp_tambahan'],
        #                 'nilai_skp_percent': data_skp_summary['nilai_skp_percent'],
        #                 'nilai_skp_tambahan_percent': data_skp_summary['nilai_skp_tambahan_percent'],
        #                 'indeks_nilai_skp': data_skp_summary['indeks_nilai_skp'],
        #                 'indeks_nilai_total': indeks_nilai_total,
        #                 'nilai_total': nilai_total,
        #             }
        #             sey_pool.write([skp_yearly_obj.id], update_values)
        return True