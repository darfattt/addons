# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime, timedelta, date
from dateutil.relativedelta import relativedelta
import time

import threading

from odoo import api, fields, models, tools, _
from odoo.exceptions import ValidationError
import kinerja_skp_constant
from odoo.addons import decimal_precision as dp
# from mx import DateTime


class KinerjaSKPTahunan(models.Model):
    _name = 'kinerja.skp.tahunan'
    _description = 'Kinerja SKP Tahunan'
    _inherit = ['mail.thread', 'ir.needaction_mixin']


    name = fields.Char(
        size=500,
        required=True,
        string='Nama Kegiatan',
        readonly=True, states={'draft': [('readonly', False)], 'new': [('readonly', False)]}
    )
    kode = fields.Char(string='Kode Kinerja', size=25, readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    kode_instansi = fields.Char(string='Kode OPD', size=2, readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    kode_program = fields.Char(string='Kode Program', size=3, readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    kode_kegiatan = fields.Char(string='Kode Kegiatan', size=2, readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    state = fields.Selection(kinerja_skp_constant.STATUS_KINERJA_SKP, string='Status', required=True,default='draft',states={'draft': [('readonly', False)],'new': [('readonly', False)]}, track_visibility='onchange' )
    lama_kegiatan = fields.Integer(string='Lama Kegiatan', required=True, readonly=True,default=12,states={'draft': [('readonly', False)],'new': [('readonly', False)]}, track_visibility='onchange')
    catatan = fields.Text(string='Catatan',readonly=True, states={'draft': [('readonly', False)], 'new': [('readonly', False)]})
    catatan_pejabat_penilai = fields.Text(string='Catatan Dari Penilai',readonly=True, states={'propose': [('readonly', False)]})
    # catatan_atasan_pejabat_penilai = fields.Text(string='Catatan Dari Atasan Penilai')
    catatan_verifikatur = fields.Text(string='Catatan Dari Verifikatur',readonly=True, states={'evaluated': [('readonly', False)]})
    satuan_lama_kegiatan = fields.Selection([('bulan', 'Bulan')], string='Satuan Waktu Lama Kegiatan', default='bulan',readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    tipe = fields.Selection(kinerja_skp_constant.TIPE_KINERJA_SKP,string='Jenis Kegiatan',required=True, readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    kategori = fields.Selection(kinerja_skp_constant.KATEGORI_KINERJA_SKP,string='Kategori',readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True, readonly=True,default = lambda *args: time.strftime('%Y'), states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    target_jumlah_kuantitas_output = fields.Float(string='Kuantitas Output', required=True,readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)],'propose': [('readonly', False)]}, digits=dp.get_precision('no_digit'), track_visibility='onchange')
    target_satuan_kuantitas_output = fields.Many2one('satuan.hitung', string='Jenis Kuantitas Output', required=True,
                                                      readonly=True, states={'draft': [('readonly', False)],
                                                                             'new': [('readonly', False)],
                                                                             'propose': [('readonly', False)],
                                                                             'correction': [('readonly', False)]}
                                                     , track_visibility='onchange'
                                                     )
    target_angka_kredit = fields.Float(string='Angka Kredit',readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)],'propose': [('readonly', False)]}, track_visibility='onchange')
    target_kualitas = fields.Float(string='Kualitas', required=True,readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)],'propose': [('readonly', False)]}, digits=dp.get_precision('no_digit'), track_visibility='onchange')
    target_waktu = fields.Integer(string='Waktu', required=True,readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)],'propose': [('readonly', False)]}, default = 12, track_visibility='onchange')
    target_satuan_waktu = fields.Selection([('bulan', 'Bulan')],string='Satuan Waktu',  default='bulan', required=False,readonly=True,states={'draft': [('readonly', False)],'new': [('readonly', False)],'propose': [('readonly', False)]}, track_visibility='onchange' )
    target_biaya = fields.Float(string='Biaya', readonly=True ,states={'draft': [('readonly', False)],'new': [('readonly', False)],'propose': [('readonly', False)]}, track_visibility='onchange')
    status_target_bulanan = fields.Selection([('belum', 'Target Bulanan Belum Dibuat'), ('sudah', 'Target Sudah Dibuat')], string='Status Target Bulanan',readonly=True)
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', required=True, readonly=True,states={'draft': [('readonly', False)]},
                              default=lambda self: self.env.user)
    pejabat_penilai_user_id = fields.Many2one('res.users', 'Pejabat Penilai', readonly=True,states={'draft': [('readonly', False)]} ,
                                              default=lambda self: self.get_pejabat_penilai_user_id()    )
    atasan_pejabat_penilai_user_id = fields.Many2one('res.users', 'Atasan Pejabat Penilai', readonly=True,states={'draft': [('readonly', False)]},
                                                     default=lambda self: self.get_atasan_pejabat_penilai_user_id())
    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur',readonly=True,states={'draft': [('readonly', False)]},
                                          default=lambda self: self.get_verifikatur_user_id())
    is_revisi = fields.Boolean(string='Tahap Revisi',default=False)
    jumlah_revisi = fields.Integer(string='Jumlah Revisi', readonly=True)
    jumlah_pengajuan_verifikasi = fields.Integer(string='Jumlah Pengajuan Verifikasi', readonly=True)
    tanggal_awal_kegiatan = fields.Date(string='Tanggal Awal Kegiatan',  copy=False, readonly=True ,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    active = fields.Boolean(string='Active',default=True)
    sequence = fields.Integer(string='Urutan Kegiatan', help="Urutan Kegiatan", readonly=True ,states={'draft': [('readonly', False)],'new': [('readonly', False)]})
    nilai_akhir = fields.Float(string='Nilai', readonly=True)
    jumlah_perhitungan = fields.Float(string='Jumlah Perhitungan', readonly=True)
    #indeks_nilai_akhir = fields.Selection([('a', 'A'), ('b', 'B'), ('c', 'C'), ('d', 'D')], 'Indeks', readonly=True)
    partner_id = fields.Many2one('res.partner',string="Data Pegawai", domain=lambda self: [ ('is_pegawai', '=', True)], readonly=True,states={'draft': [('readonly', False)]},
                                 default=lambda self: self.get_partner_id())
    tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    jabatan_id = fields.Many2one('jabatan', string="Jabatan", readonly=True,states={'draft': [('readonly', False)]},
                                 default=lambda self: self.get_jabatan_id())
    uraian_tugas_jabatan_id = fields.Many2one('uraian.tugas.jabatan', string="Uraian Tugas", readonly=True,states={'draft': [('readonly', False)]})
    company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI,default=lambda self: self.get_company_id())
    currency_id = fields.Many2one('res.currency', string='Currency')
    kinerja_skp_bulanan_ids = fields.One2many('kinerja.skp.bulanan', 'kinerja_skp_tahunan_id', string='Target Bulanan', order='periode_bulan', readonly=True ,states={'draft': [('readonly', False)],'new': [('readonly', False)],'propose': [('readonly', False)]})
    # total_biaya_bulanan = fields.function(_get_total_target_biaya_, method=True, readonly=True,
    #                                      string='Total Biaya Hasil Generate', store=False),
    # total_angka_kredit_bulanan = fields.function(_get_total_target_angka_kredit, method=True, readonly=True,
    #                                             string='Total Angka Kredit Hasil Generate', store=False
    #                                             , digits=dp.get_precision('angka_kredit')),
    #is_realisasi_ko_valid = fields.function(_is_realisasi_ko_valid, string='Realisasi Kuantitas Output Valid',
    #                                        type='boolean', fnct_search=_search_is_realisasi_ko_valid),

    pencapaian_waktu = fields.Float(string='Pencapaian Waktu', readonly=True ,digits=dp.get_precision('no_digit'))
    pencapaian_biaya = fields.Float(string='Pencapaian Biaya', readonly=True ,digits=dp.get_precision('no_digit'))


    # Form Handling
    @api.onchange('lama_kegiatan')
    def onchange_lama_kegiatan(self):
        self.target_waktu = self.lama_kegiatan or 0

    @api.onchange('uraian_tugas_jabatan_id')
    def onchange_lama_kegiatan(self):
        self.name = self.uraian_tugas_jabatan_id and self.uraian_tugas_jabatan_id.name or False

    @api.onchange('name')
    def onchange_name(self):
        print 'name : ',self.name
        if self.kinerja_skp_bulanan_ids:
            for kinerja_skp in self.kinerja_skp_bulanan_ids :
                kinerja_skp.name =self.name

    # main process
    @api.one
    def generate_target_realisasi_bulanan(self):
        print "generate taget realisasi bulanan"
        kinerja_skp_bulanan_ids = self.kinerja_skp_bulanan_ids
        print "kinerja_skp_bulanan_ids ",kinerja_skp_bulanan_ids
        for skp_bulanan in kinerja_skp_bulanan_ids:
            skp_bulanan.active = False
            skp_bulanan.state = 'cancelled'

        description = self.name
        lama_kegiatan = self.lama_kegiatan
        user_id = self.user_id.id
        target_period_month = 'xx'
        company_id = None
        currency_id = None
        verifikatur_user_id = None
        employee = self.partner_id
        print 'partner id : ',employee.pejabat_penilai_partner_id

        if not employee:
            raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Ada Beberapa Informasi Kepegawaian Belum Diisi, Khususnya Data Pejabat Penilai Dan Atasan Banding.'))
        else:
            company = employee.company_id
            company_id = company.id
            currency_id = employee.company_id and employee.company_id.currency_id and employee.company_id.currency_id.id

            if not company_id:
                raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena OPD/Dinas Pegawai Belum Dilengkapi.'))

            if not self.verifikatur_user_id:
                if not company.verifikatur_user_id:
                    raise ValidationError(_('Verifikatur Dari BKD Belum Diupdate,  Silahkan hubungi Admin Atau isi Data Pemeriksa.'))
                else:
                    verifikatur_user_id = company.verifikatur_user_id.id
            else:
                verifikatur_user_id = self.verifikatur_user_id.id
            if not employee.pejabat_penilai_partner_id:
                raise ValidationError(
                    _('Proses Tidak Dapat Dilanjutkan Karena Data Atasan Langsung (Pejabat Penilai) Belum Terisi.'))
            if not employee.pejabat_penilai_partner_id.user_id:
                raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Atasan Langsung (Pejabat Penilai) Belum Melakukan Proses Aktifasi.'))
            if not employee.atasan_pejabat_penilai_partner_id:
                raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Atasan Banding (Pejabat Pengajuan Banding) Belum Terisi.'))

            if not employee.atasan_pejabat_penilai_partner_id.user_id:
                raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Atasan Banding (Pejabat Pengajuan Banding) Belum Melakukan Proses Aktifasi.'))

            if not employee.tipe_jabatan or not employee.jabatan_id or not employee.golongan_id:
                raise ValidationError(_('Proses Tidak Dapat Dilanjutkan Karena Data Jabatan Dan Pangkat Belum Diiisi.'))

        pejabat_penilai_user_id = self.pejabat_penilai_user_id.id
        atasan_pejabat_penilai_user_id = self.atasan_pejabat_penilai_user_id.id

        if not self.pejabat_penilai_user_id.id:
            pejabat_penilai_user_id = employee.pejabat_penilai_partner_id.user_id.id
        if not self.atasan_pejabat_penilai_user_id.id:
            atasan_pejabat_penilai_user_id = employee.atasan_pejabat_penilai_partner_id.user_id.id

        # init code:
        kode_kinerja = None
        if self.kode_instansi and self.kode_program and self.kode_kegiatan:
            kode_kinerja = self.kode_instansi + '.' + self.kode_program + '.' + self.kode_kegiatan

        # kinerja_skp_bulanan = self.env['kinerja.skp.bulanan']

        # Update Task Target Bulanan
        now = datetime.today()
        part_jumlah_kuantitas_output = 0
        part_angka_kredit = 0
        part_biaya = 0
        kuantitas = self.target_jumlah_kuantitas_output
        ang_kredit = self.target_angka_kredit
        biaya = self.target_biaya
        x_kuantitas = kuantitas / lama_kegiatan
        y_kuantitas = kuantitas % lama_kegiatan
        x_kredit = ang_kredit / lama_kegiatan
        y_kredit = ang_kredit % lama_kegiatan
        x_biaya = biaya / lama_kegiatan
        y_biaya = biaya % lama_kegiatan
        first_task_id = None
        sum_of_balance_biaya = 0
        if self.tanggal_awal_kegiatan:
            curr_date = datetime.strptime(self.tanggal_awal_kegiatan, '%Y-%m-%d')
        else:
            january = date(int(now.year),1,1)
            curr_date = datetime.strptime(january.strftime('%Y-%m-%d'), '%Y-%m-%d')
        first_date = curr_date
        # print "THIS IS A DATE ",curr_date
        for i in range(0, lama_kegiatan):
            default_kinerja_bulanan = {}
            default_kinerja_bulanan.update({
                'kinerja_skp_tahunan_id': self.id,
                'user_id': user_id,
                'company_id': company_id,
                'name': self.name,
                'kode': kode_kinerja,
                'kode_instansi': self.kode_instansi,
                'kode_program': self.kode_program,
                'kode_kegiatan': self.kode_kegiatan,
                'tipe': self.tipe,
                'kategori': self.kategori,
                'periode_tahun': self.periode_tahun,
                'target_jumlah_kuantitas_output': self.target_jumlah_kuantitas_output,
                'target_satuan_kuantitas_output': self.target_satuan_kuantitas_output.id or None,
                'target_angka_kredit': self.target_angka_kredit,
                'target_kualitas': self.target_kualitas,
                'target_waktu': self.target_waktu,
                'target_satuan_waktu': 'hari',
                'target_biaya': self.target_biaya,
                'pejabat_penilai_user_id': pejabat_penilai_user_id or False,
                'atasan_pejabat_penilai_user_id': atasan_pejabat_penilai_user_id or False,
                'verifikatur_user_id': verifikatur_user_id or False,
                'currency_id': currency_id,
                'jabatan_id': self.jabatan_id and self.jabatan_id.id or False,
                'uraian_tugas_jabatan_id': self.uraian_tugas_jabatan_id and self.uraian_tugas_jabatan_id.id or False,
                'active': True,
            })
            # Jumlah Kuantitas Output
            if kuantitas > 0:
                if i < y_kuantitas:
                    part_jumlah_kuantitas_output = x_kuantitas + 1
                else:
                    part_jumlah_kuantitas_output = x_kuantitas
            # angka Kredit
            # if ang_kredit >0 :
            #    if i < y_kredit :
            #        part_angka_kredit=x_kredit+1
            #    else :
            part_angka_kredit = x_kredit
            # Biaya
            if biaya > 0:
                part_biaya = round(x_biaya)
                sum_of_balance_biaya += part_biaya
            next_date = curr_date + relativedelta(months=+i) #dateTime.RelativeDateTime(months=i)
            periode_bulan = next_date.strftime('%m')
            default_kinerja_bulanan.update({
                'periode_bulan': periode_bulan,
                'target_jumlah_kuantitas_output': part_jumlah_kuantitas_output,
                'target_waktu': 20,
                'target_angka_kredit': part_angka_kredit,
                'target_biaya': part_biaya,
            })
            tanggal_awal_kegiatan = 'xx'
            date_end = 'xx'
            state = 'draft'
            default_kinerja_bulanan.update({'state': state,})
            if i == (lama_kegiatan - 1):
                balancing_biaya = self.target_biaya - sum_of_balance_biaya
                default_kinerja_bulanan.update({
                    'target_biaya': balancing_biaya + part_biaya
                })
                # task_pool.write(cr, uid, task_id,update_biaya)

            # insert task
            # kinerja_skp_bulanan = kinerja_skp_bulanan.copy(default_kinerja_bulanan);
            task_id = self.env['kinerja.skp.bulanan'].create(default_kinerja_bulanan)

        # Update Status Target Bulanan
        update_target = {
                'status_target_bulanan': 'sudah',
                'pejabat_penilai_user_id': pejabat_penilai_user_id or False,
                'atasan_pejabat_penilai_user_id': atasan_pejabat_penilai_user_id or False,
                'verifikatur_user_id': verifikatur_user_id or False,
                # 'tanggal_awal_kegiatan':first_date or False
        }

        self.write(update_target)

        return True;

    # work flow function
    @api.one
    def set_draft(self):
        self.state = 'draft'

    @api.one
    def set_new(self):
        self.state = 'new'

    @api.one
    def set_propose(self):
        if not self.kinerja_skp_bulanan_ids:
            raise ValidationError(_('Proses pengajuan terhadap pejabat penilai tidak bisa dilakukan. Harap "Generate Target Bulanan" terlebih dahulu.'))
        if len(self.kinerja_skp_bulanan_ids) <= 0:
            raise ValidationError(_(
                'Proses pengajuan terhadap pejabat penilai tidak bisa dilakukan. Harap "Generate Target Bulanan" terlebih dahulu.'))
        if self.lama_kegiatan != self.target_waktu :
            raise ValidationError(_('Penyusunan Waktu Antara Lama Kegiatan Dan Target Waktu Harus Sama'))

        total_biaya = 0
        total_angka_kredit = 0
        for skp_bulanan in self.kinerja_skp_bulanan_ids:
            if skp_bulanan.target_jumlah_kuantitas_output == 0:
                raise ValidationError(_('Penyusunan Realisasi Kuantitas Output Tidak Boleh Ada Yang 0'))
            total_biaya+= skp_bulanan.target_biaya
            total_angka_kredit+= skp_bulanan.target_angka_kredit

        if self.target_biaya>0 and self.target_biaya!= total_biaya:
            raise ValidationError(_('Penyusunan target biaya tidak sama dengan target bulanan'))
        if self.target_angka_kredit>0 and self.target_angka_kredit!= total_angka_kredit:
            raise ValidationError(_('Penyusunan target angka kredit tidak sama dengan target bulanan'))

        self.state = 'propose'


    @api.one
    def set_propose_rejected(self):
        self.state = 'new'


    @api.one
    def set_evaluated(self):
        self.state = 'evaluated'
        self.jumlah_pengajuan_verifikasi+=1

    @api.one
    def set_evaluate_rejected(self):
        self.state = 'propose'

    @api.one
    def set_confirm(self):
        self.state = 'confirm'
        self.is_revisi = False
        for skp_bulanan in self.kinerja_skp_bulanan_ids:
            if self.jumlah_revisi == 0:
                skp_bulanan.state = 'realisasi'
            skp_bulanan.status_kinerja_tahunan = self.state

    @api.one
    def set_reconfirm(self):
        self.state = 'evaluated'
        for skp_bulanan in self.kinerja_skp_bulanan_ids:
            if self.jumlah_revisi == 0:
                skp_bulanan.state = 'draft'
            skp_bulanan.status_kinerja_tahunan = self.state

    @api.one
    def set_cancel(self):
        if not self.is_revisi :
            self.state = 'cancelled'
            self.active = False
        else :
            raise ValidationError('Target tidak dapat dibatalkan, karena sedang dalam proses pengajuan revisi')

    @api.one
    def set_correction_reject(self):
        self.state = 'confirm'
        for skp_bulanan in self.kinerja_skp_bulanan_ids:
            skp_bulanan.status_kinerja_tahunan = self.state

    @api.one
    def set_correction_approve(self):
        self.state = 'new'
        self.is_revisi = True
        self.jumlah_revisi = self.jumlah_revisi+1
        for skp_bulanan in self.kinerja_skp_bulanan_ids:
            skp_bulanan.status_kinerja_tahunan = self.state
    @api.one
    def set_propose_correction(self):
        self.state = 'propose_correction'
        for skp_bulanan in self.kinerja_skp_bulanan_ids:
            skp_bulanan.status_kinerja_tahunan = self.state

    @api.one
    def set_propose_to_close(self):
        self.state = 'propose_to_close'

    @api.one
    def set_cancelling_closed_target(self):
        self.state = 'cancel'

    @api.one
    def set_closing_reject(self):
        self.state = 'confirm'

    @api.one
    def set_closing_approve(self):
        self.state = 'closed'

    @api.multi
    def action_tolak_penilaian(self):
        self.ensure_one()
        view_ref = self.env.ref('kinerja_skp.action_tolak_penilaian_popup_form_view')
        return {
            'name': _("Pengajuan Penilaian Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'kinerja.skp.tahunan.tolak.penilaian',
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
    def action_tolak_verifikasi(self):
        print 'action_tolak_verifikasi'
        self.ensure_one()
        view_ref = self.env.ref('kinerja_skp.action_tolak_verifikasi_popup_form_view')
        return {
            'name': _("Pengajuan Verifikasi Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'kinerja.skp.tahunan.tolak.verifikasi',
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
    def update_progress_bulanan(self):
        total_realisasi_waktu =0
        total_realisasi_biaya = 0
        self.pencapaian_waktu = 0
        self.pencapaian_biaya = 0
        for skp_bulanan in self.kinerja_skp_bulanan_ids:
            print skp_bulanan.periode_bulan , ' ' , skp_bulanan.state
            if skp_bulanan.state == 'done' :
                total_realisasi_biaya+= skp_bulanan.realisasi_biaya
                total_realisasi_waktu+=1
        print total_realisasi_waktu, ' - ',total_realisasi_biaya
        if self.target_waktu>0 and total_realisasi_waktu>0:
            self.pencapaian_waktu = (float(total_realisasi_waktu)/float(self.target_waktu)) * 100
        if self.target_biaya and total_realisasi_biaya:
            self.pencapaian_biaya = (float(total_realisasi_biaya)/float(self.target_biaya)) * 100
        print self.target_waktu, ' ', self.pencapaian_waktu


    # get default value using lambda
    def get_pejabat_penilai_user_id(self):
        pejabat_penilai_partner_id = self.env.user.partner_id.pejabat_penilai_partner_id
        if pejabat_penilai_partner_id:
            if pejabat_penilai_partner_id.user_id:
                return pejabat_penilai_partner_id.user_id
        return False

    def get_atasan_pejabat_penilai_user_id(self):
        print "get atasan pejabat penilai"
        atasan_pejabat_penilai_partner_id = self.env.user.partner_id.atasan_pejabat_penilai_partner_id
        print atasan_pejabat_penilai_partner_id
        if atasan_pejabat_penilai_partner_id:
            print "atasan_pejabat_penilai_partner_id.user_id ",atasan_pejabat_penilai_partner_id.user_id
            if atasan_pejabat_penilai_partner_id.user_id:
                return atasan_pejabat_penilai_partner_id.user_id
        return False

    def get_verifikatur_user_id(self):
        return self.env.user.company_id.verifikatur_user_id

    def get_company_id(self):
        return self.env.user.company_id

    def get_partner_id(self):
        return self.env.user.partner_id

    def get_jabatan_id(self):
        return self.env.user.partner_id.jabatan_id