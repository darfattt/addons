# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime
import time

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.addons.kinerja_skp.models import kinerja_skp_constant


class PerilakuKerja(models.Model):
    _name = "perilaku.kerja"
    _description = "Perilaku Kerja"
    _inherit = ['mail.thread', 'ir.needaction_mixin']

    name = fields.Char(
        string='Periode Perilaku Kerja',
        size=100,
        required=True,
        readonly=True,
        states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]}
    )
    is_inisiasi_komitmen = fields.Boolean(string='Active',default=False)

    active = fields.Boolean(string='Active',default=True)
    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True, readonly=True,
                                default=lambda *args: time.strftime('%Y'),
                                states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]})
    periode_bulan = fields.Selection(kinerja_skp_constant.PERIODE_BULAN, string='Periode Bulan')
    state = fields.Selection(kinerja_skp_constant.STATUS_KINERJA_SKP_BULANAN, string='Status', required=True,
                             default='draft',
                             states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]}
                             , track_visibility='onchange')
    catatan = fields.Text(string='Catatan', states={'draft': [('readonly', False)], 'realisasi': [('readonly', False)]}, track_visibility='onchange')
    catatan_pejabat_penilai = fields.Text(string='Catatan Dari Atasan', track_visibility='onchange')
    catatan_verifikatur = fields.Text(string='Catatan Dari BKD', track_visibility='onchange')
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', )
    pejabat_penilai_user_id = fields.Many2one('res.users', 'Pejabat Penilai', )
    atasan_pejabat_penilai_user_id = fields.Many2one('res.users', 'Atasan Pejabat Penilai', )
    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur', )
    is_suggest = fields.Boolean('Tambahkan Koreski Penilaian')
    is_appeal = fields.Boolean('Tambahkan Koreski Banding')
    is_control = fields.Boolean('Verifikasi Penilaian')
    company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI)
    partner_id = fields.Many2one('res.partner',string="Data Pegawai", domain=lambda self: [ ('is_pegawai', '=', True)], readonly=True,states={'draft': [('readonly', False)]})
    jabatan_id = fields.Many2one('jabatan', string="Jabatan", readonly=True,states={'draft': [('readonly', False)]})
    tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    # poin Perilaku
    realisasi_jumlah_konsumen_pelayanan = fields.Integer('Jumlah Pelayanan', track_visibility='onchange')
    realisasi_jumlah_tidakpuas_pelayanan = fields.Integer('Jumlah Ketidakpuasan Pelayanan', track_visibility='onchange')
    realisasi_satuan_jumlah_konsumen_pelayanan = fields.Many2one('satuan.hitung', 'Satuan Nilai Konsumen', track_visibility='onchange')
    realisasi_ketepatan_laporan_spj = fields.Many2one('acuan.penilaian', 'Ketepatan Laporan SPJ',
                                                       domain=[('type', '=', 'orientasi'),
                                                               ('kategori_orientasi', '=', 'ketepatan_laporan_spj'),
                                                               ('active', '=', True)], track_visibility='onchange')
    realisasi_ketepatan_laporan_ukp4 = fields.Many2one('acuan.penilaian', 'Ketepatan Laporan UKP4',
                                                        domain=[('type', '=', 'orientasi'),
                                                                ('kategori_orientasi', '=', 'ketepatan_laporan_ukp4'),
                                                                ('active', '=', True)], track_visibility='onchange')
    realisasi_efisiensi_biaya_operasional = fields.Many2one('acuan.penilaian', 'Efisiensi Biaya Operasional Kantor',
                                                             domain=[('type', '=', 'orientasi'), (
                                                             'kategori_orientasi', '=', 'efisiensi_biaya_operasional'),
                                                                     ('active', '=', True)], track_visibility='onchange')
    realisasi_apel_pagi = fields.Integer('Jumlah Apel Pagi', track_visibility='onchange')
    realisasi_hadir_apel_pagi = fields.Integer('Kehadiran Apel Pagi', track_visibility='onchange')
    realisasi_upacara_hari_besar = fields.Integer('Upacara Hari Besar', track_visibility='onchange')
    realisasi_integritas_presiden = fields.Boolean('Presiden', track_visibility='onchange')
    realisasi_integritas_gubernur = fields.Boolean('Gubernur', track_visibility='onchange')
    realisasi_integritas_kepalaopd = fields.Boolean('Kepala '+kinerja_skp_constant.KATEGORI_INSTANSI, track_visibility='onchange')
    realisasi_integritas_atasan = fields.Boolean('Atasan Langsung', track_visibility='onchange')
    realisasi_integritas_lainlain = fields.Boolean('Lain Lain', track_visibility='onchange')
    realisasi_integritas_es1 = fields.Boolean('Pejabat Eselon I', track_visibility='onchange')
    realisasi_integritas_es2 = fields.Boolean('Pejabat Eselon II', track_visibility='onchange')
    realisasi_integritas_es3 = fields.Boolean('Pejabat Eselon III', track_visibility='onchange')
    realisasi_integritas_es4 = fields.Boolean('Pejabat Eselon IV', track_visibility='onchange')
    realisasi_integritas_hukuman = fields.Selection(
        [('ya', 'Terkena Hukuman Disiplin'), ('tidak', 'Tidak Terkena Hukuman Disiplin')], 'Ada Hukuman Disiplin',
        help="Jika Ada Hukuman Disiplin, Atau Tidak ", track_visibility='onchange' ,default='tidak')
    # fields.Boolean('Ada Hukuman Disiplin',help="Jika Ada Hukuman Disiplin, Ceklis Di Kotak Ini")
    realisasi_integritas_hukuman_ringan = fields.Boolean('Ringan', track_visibility='onchange')
    realisasi_integritas_hukuman_sedang = fields.Boolean('Sedang', track_visibility='onchange')
    realisasi_integritas_hukuman_berat = fields.Boolean('Berat', track_visibility='onchange')
    realisasi_hadir_hari_kerja = fields.Integer('Kehadiran Hari Kerja', track_visibility='onchange')
    realisasi_hadir_jam_kerja = fields.Integer('Kehadiran Jam Kerja', track_visibility='onchange')
    realisasi_jumlah_hari_kerja = fields.Integer('Jumlah Hari Kerja', track_visibility='onchange')
    realisasi_jumlah_jam_kerja = fields.Integer('Jumlah Jam Kerja', track_visibility='onchange')
    realisasi_hadir_upacara_hari_besar = fields.Integer('Kehadiran Upacara Hari Besar', track_visibility='onchange')
    realisasi_kerjasama_nasional = fields.Boolean('Nasional', track_visibility='onchange')
    realisasi_kerjasama_gubernur = fields.Boolean('Provinsi', track_visibility='onchange')
    realisasi_kerjasama_kepalaopd = fields.Boolean(kinerja_skp_constant.KATEGORI_INSTANSI, track_visibility='onchange')
    realisasi_kerjasama_atasan = fields.Boolean('Atasan Langsung', track_visibility='onchange')
    realisasi_kerjasama_lainlain = fields.Boolean('Lain Lain', track_visibility='onchange')
    realisasi_kerjasama_rapat_atasan = fields.Boolean('Rapat Atasan Langsung', track_visibility='onchange')
    realisasi_kerjasama_rapat_perangkat_daerah = fields.Boolean('Rapat Perangkat Daerah', track_visibility='onchange')
    realisasi_kerjasama_rapat_provinsi = fields.Boolean('Rapat Provinsi', track_visibility='onchange')
    realisasi_kerjasama_rapat_nasional = fields.Boolean('Rapat Nasional', track_visibility='onchange')
    realisasi_kepemimpinan_nasional = fields.Boolean('Nasional', track_visibility='onchange')
    realisasi_kepemimpinan_gubernur = fields.Boolean('Provinsi', track_visibility='onchange')
    realisasi_kepemimpinan_kepalaopd = fields.Boolean(kinerja_skp_constant.KATEGORI_INSTANSI, track_visibility='onchange')
    realisasi_kepemimpinan_atasan = fields.Boolean('Atasan Langsung', track_visibility='onchange')
    realisasi_kepemimpinan_lainlain = fields.Boolean('Lain Lain', track_visibility='onchange')
    realisasi_kepemimpinan_narsum_unitkerja = fields.Boolean('Narasumber Kerja Atasan Langsung', track_visibility='onchange')
    realisasi_kepemimpinan_narsum_perangkat_daerah = fields.Boolean('Narasumber Perangkat Daerah', track_visibility='onchange')
    realisasi_kepemimpinan_narsum_provinsi = fields.Boolean('Narasumber Provinsi', track_visibility='onchange')
    realisasi_kepemimpinan_narsum_nasional = fields.Boolean('Narasumber Nasional', track_visibility='onchange')
    lookup_apel_pagi = fields.Integer('Jumlah Apel Pagi', readonly=True)
    lookup_jumlah_hari_kerja = fields.Integer('Jumlah Hari Kerja', readonly=True)
    lookup_jumlah_jam_kerja = fields.Integer('Jumlah Jam Kerja', readonly=True)
    lookup_upacara_hari_besar = fields.Integer('Upacara Hari Besar', readonly=True)
    lookup_biaya = fields.Float('Verifikasi Biaya', readonly=True)
    control_count = fields.Integer('Jumlah Pengajuan Verifikasi', readonly=True)
    nilai_akhir = fields.Float('Nilai', readonly=True, track_visibility='onchange')
    nilai_sementara = fields.Float('Nilai Sementara', readonly=True)

    nilai_kepemimpinan = fields.Float('Nilai Kepemimpinan', readonly=True, track_visibility='onchange')
    nilai_kerjasama = fields.Float('Nilai Kerjasama', readonly=True, track_visibility='onchange')
    nilai_integritas = fields.Float('Nilai Integritas', readonly=True, track_visibility='onchange')
    nilai_komitmen = fields.Float('Nilai Komitmen', readonly=True, track_visibility='onchange')
    nilai_disiplin = fields.Float('Nilai Disiplin', readonly=True, track_visibility='onchange')
    nilai_pelayanan = fields.Float('Nilai Pelayanan', readonly=True, track_visibility='onchange')

    jumlah_perhitungan = fields.Float('Jumlah Perhitungan', readonly=True)
    indeks_nilai = fields.Char('Indeks', size=20, readonly=True)
    komitmen_verifikasi_notsame = fields.Boolean('Status Verifikasi Komitmen')

    currency_id = fields.Many2one('res.currency', string='Currency')
    is_kepala_opd = fields.Boolean(string='Tugas Untuk Kepala '+kinerja_skp_constant.KATEGORI_INSTANSI, default=False)
    use_target_for_calculation = fields.Boolean('Perhitungan Menggunakan Target')
    # attachment
    realisasi_integritas_presiden_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_integritas_gubernur_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_integritas_kepalaopd_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_integritas_es1_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_integritas_es2_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')

    realisasi_kerjasama_nasional_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kerjasama_gubernur_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kerjasama_kepalaopd_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kerjasama_lainlain_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kerjasama_rapat_provinsi_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kerjasama_rapat_nasional_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')

    realisasi_kepemimpinan_nasional_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kepemimpinan_gubernur_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kepemimpinan_kepalaopd_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kepemimpinan_lainlain_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kepemimpinan_narsum_unitkerja_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kepemimpinan_narsum_provinsi_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')
    realisasi_kepemimpinan_narsum_nasional_attach = fields.Char('No Bukti', size=50, placeholder='No SK/Bukti...')

    # date
    realisasi_integritas_presiden_date = fields.Date('Tanggal SK/Bukti')
    realisasi_integritas_gubernur_date = fields.Date('Tanggal SK/Bukti')
    realisasi_integritas_kepalaopd_date = fields.Date('Tanggal SK/Bukti')
    realisasi_integritas_es1_date = fields.Date('Tanggal SK/Bukti')
    realisasi_integritas_es2_date = fields.Date('Tanggal SK/Bukti')

    realisasi_kerjasama_nasional_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kerjasama_gubernur_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kerjasama_kepalaopd_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kerjasama_lainlain_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kerjasama_rapat_provinsi_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kerjasama_rapat_nasional_date = fields.Date('Tanggal SK/Bukti')

    realisasi_kepemimpinan_nasional_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kepemimpinan_gubernur_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kepemimpinan_kepalaopd_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kepemimpinan_lainlain_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kepemimpinan_narsum_unitkerja_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kepemimpinan_narsum_provinsi_date = fields.Date('Tanggal SK/Bukti')
    realisasi_kepemimpinan_narsum_nasional_date = fields.Date('Tanggal SK/Bukti')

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
        if not self.is_inisiasi_komitmen:
            self.fill_lookup_inisiasi_perilaku_komitmen()

    @api.multi
    def set_evaluated(self):
        self.state = 'evaluated'
        if not self.is_inisiasi_komitmen:
            self.fill_lookup_inisiasi_perilaku_komitmen()

    @api.one
    def do_task_poin_calculation(self):
        update_poin = self.prepare_task_poin_calculation()
        print 'update poin ', update_poin
        if update_poin:
            self.write(update_poin[0])
        return True

    @api.one
    def prepare_task_poin_calculation(self):
        lookup_nilai_pool = self.env['acuan.penilaian']
        task_obj = self
        if task_obj:
            vals = {}

            # close task...
            nilai_orientasi_pelayanan = 0
            nilai_integritas = 0
            nilai_komitment = 0
            nilai_disiplin = 0
            nilai_kerjasama = 0
            nilai_kepemimpinan = 0
            nilai_akhir = 0
            jumlah_perhitungan = 0
            indeks_nilai = 'a'

            employee = task_obj.partner_id
            job_type = task_obj.tipe_jabatan

            if not employee:
                raise ValidationError(
                    _('Proses Tidak Dapat Dilanjutkan Karena User Login Belum Dikaitkan Dengan Data Pegawai.'))
            else:
                if not job_type:
                    job_type = employee.tipe_jabatan
                    if not job_type:
                        raise ValidationError(
                            _('Jenis Jabatan Pegawai Belum Diisi, Harap Dilengkapi Terlebih Dahulu Di Data Pegawai, Atau Data Jabatan.'))
            if task_obj:
                if task_obj.periode_bulan:
                    # ORIENTASI PELAYANAN
                    if task_obj.realisasi_jumlah_konsumen_pelayanan > 0:
                        x = float(task_obj.realisasi_jumlah_konsumen_pelayanan)
                        y = float(task_obj.realisasi_jumlah_tidakpuas_pelayanan)
                        a = ((x - y) / x) * 100
                        # PENILAIAN TAMBAHAN JIKA KEPALA OPD
                        if task_obj.is_kepala_opd:
                            a_efisiensi = a_ukp4 = a_spj = 0
                            lookup_nilai_obj = lookup_nilai_pool.search([('kategori_nilai', '=', 'threshold'),
                                                                                 ('active', '=', True),
                                                                                 ('type', '=', 'orientasi')
                                , ('nilai_bawah', '<=', task_obj.realisasi_jumlah_konsumen_pelayanan), (
                                                                                 'nilai_atas', '>=',
                                                                                 task_obj.realisasi_jumlah_konsumen_pelayanan)])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                a = lookup_nilai.nilai_tunggal
                            if task_obj.realisasi_ketepatan_laporan_spj:
                                a_spj = task_obj.realisasi_ketepatan_laporan_spj.nilai_tunggal
                            if task_obj.realisasi_ketepatan_laporan_ukp4:
                                a_ukp4 = task_obj.realisasi_ketepatan_laporan_ukp4.nilai_tunggal
                            if task_obj.realisasi_efisiensi_biaya_operasional:
                                a_efisiensi = task_obj.realisasi_efisiensi_biaya_operasional.nilai_tunggal

                            nilai_orientasi_pelayanan = a + a_efisiensi + a_ukp4 + a_spj
                        else:
                            nilai_orientasi_pelayanan = a

                    print "Total Nilai nilai_rientasi_pelayanan : ", nilai_orientasi_pelayanan
                    if nilai_orientasi_pelayanan > 100:
                        nilai_orientasi_pelayanan = 100;
                    # Komitment : =(H66/G66)*100
                    nilai_apel_pagi = nilai_upacara_hari_besar = 0

                    if task_obj.realisasi_apel_pagi == 0 or task_obj.realisasi_jumlah_jam_kerja == 0 or task_obj.realisasi_jumlah_hari_kerja == 0:
                        raise ValidationError(
                            _('Proses Penilaian Data Tidak Bisa Dilanjutkan, Silakan Klik Tombol Lookup Data Inisiasi. Jika Masih 0 Silakan Isi Di Menu Inisiasi Hari Kerja'))

                    if task_obj.realisasi_apel_pagi > 0:
                        x = float(task_obj.realisasi_hadir_apel_pagi)
                        y = float(task_obj.realisasi_apel_pagi)
                        a = (x / y) * 100

                        nilai_apel_pagi = a
                        nilai_upacara_hari_besar = task_obj.realisasi_hadir_upacara_hari_besar

                        if nilai_apel_pagi < 50.0 and (
                                nilai_upacara_hari_besar == 0 and task_obj.realisasi_upacara_hari_besar != 0):
                            nilai_komitment = (nilai_apel_pagi - 10) + nilai_upacara_hari_besar
                        else:
                            nilai_komitment = nilai_apel_pagi  # + nilai_upacara_hari_besar
                            # print "Nilai Komitment| Apel  : ", nilai_apel_pagi , "| Upacara :", nilai_upacara_hari_besar, " = ", nilai_komitment
                    if nilai_komitment > 100:
                        nilai_komitment = 100;
                    # Disiplin : =(H68/G68)G68*100
                    nilai_hari_kerja = nilai_hadir_jam_kerja = 0
                    if task_obj.realisasi_hadir_hari_kerja > 0 and task_obj.realisasi_hadir_jam_kerja > 0:
                        x = float(task_obj.realisasi_hadir_hari_kerja)
                        y = float(task_obj.realisasi_jumlah_hari_kerja)
                        a = (x / y) * 100
                        nilai_hari_kerja = a
                        x = float(task_obj.realisasi_hadir_jam_kerja)
                        y = float(task_obj.realisasi_jumlah_jam_kerja)
                        a = (x / y) * 100
                        nilai_hadir_jam_kerja = a

                        nilai_disiplin = (nilai_hari_kerja + nilai_hadir_jam_kerja) / 2
                        #    print 'nilai_hari_kerja ', nilai_hari_kerja, ' dan jam kerja ', nilai_hadir_jam_kerja, " = ", nilai_disiplin
                    if nilai_disiplin > 100:
                        nilai_disiplin = 100;
                    # INTEGRITAS!!!!!!!!!!!!!!!!!!!!!
                    integritas = 0
                    nilai_integritas_lainlain = nilai_integritas_atasan = nilai_integritas_kepalaopd = nilai_integritas_gubernur = nilai_integritas_presiden = 0
                    nilai_hukuman_disiplin = nilai_hukuman_ringan = nilai_hukuman_sedang = nilai_hukuman_berat = 0
                    if task_obj.realisasi_integritas_atasan:
                        lookup_nilai_obj = lookup_nilai_pool.search([('kategori_integritas', '=', 'atasan'),
                                                                             ('active', '=', True),
                                                                             ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj :
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_integritas = lookup_nilai.nilai_tunggal
                            integritas += 1
                    if task_obj.realisasi_integritas_presiden:
                        lookup_nilai_obj = lookup_nilai_pool.search([('kategori_integritas', '=', 'presiden'),
                                                                             ('active', '=', True),
                                                                             ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            if task_obj.realisasi_integritas_atasan:
                                nilai_integritas = nilai_integritas + lookup_nilai.nilai_tambahan
                            else:
                                nilai_integritas = lookup_nilai.nilai_tunggal
                            integritas += 1
                    if task_obj.realisasi_integritas_gubernur:
                        lookup_nilai_obj = lookup_nilai_pool.search([('kategori_integritas', '=', 'gubernur'),
                                                                             ('active', '=', True),
                                                                             ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            if integritas != 0:
                                nilai_integritas = nilai_integritas + lookup_nilai.nilai_tambahan
                            else:
                                nilai_integritas = lookup_nilai.nilai_tunggal
                            integritas += 1
                    if task_obj.realisasi_integritas_kepalaopd:
                        lookup_nilai_obj = lookup_nilai_pool.search([('kategori_integritas', '=', 'kepalaopd'),
                                                                             ('active', '=', True),
                                                                             ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            if integritas != 0:
                                nilai_integritas = nilai_integritas + lookup_nilai.nilai_tambahan
                            else:
                                nilai_integritas = lookup_nilai.nilai_tunggal
                            integritas += 1
                    # if task_obj.realisasi_integritas_lainlain :
                    if task_obj.realisasi_integritas_es4:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_integritas', '=', 'pejabat_es4'),
                                                                    ('active', '=', True), ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_integritas = nilai_integritas + lookup_nilai.nilai_tambahan
                            integritas += 1
                    if task_obj.realisasi_integritas_es3:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_integritas', '=', 'pejabat_es3'),
                                                                    ('active', '=', True), ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_integritas = nilai_integritas + lookup_nilai.nilai_tambahan
                            integritas += 1
                    if task_obj.realisasi_integritas_es3:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_integritas', '=', 'pejabat_es2'),
                                                                    ('active', '=', True), ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_integritas = nilai_integritas + lookup_nilai.nilai_tambahan
                            integritas += 1
                    if task_obj.realisasi_integritas_es1:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_integritas', '=', 'pejabat_es1'),
                                                                    ('active', '=', True), ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_integritas = nilai_integritas + lookup_nilai.nilai_tambahan
                            integritas += 1
                    # HUKUMAN DISIPLIN
                    if task_obj.realisasi_integritas_hukuman and task_obj.realisasi_integritas_hukuman == 'tidak':
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_integritas', '=', 'tidak_hukuman'),
                                                                    ('active', '=', True), ('tipe', '=', 'integritas')])
                        if lookup_nilai_obj:
                            lookup_nilai =  lookup_nilai_obj[0]
                            nilai_hukuman_disiplin = lookup_nilai.nilai_tunggal
                    elif task_obj.realisasi_integritas_hukuman and task_obj.realisasi_integritas_hukuman == 'ya':
                        if task_obj.realisasi_integritas_hukuman_berat:
                            lookup_nilai_obj = lookup_nilai_pool.search(
                                                                       [('kategori_integritas', '=', 'hukuman_berat'),
                                                                        ('active', '=', True),
                                                                        ('tipe', '=', 'integritas')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                nilai_hukuman_berat = lookup_nilai.nilai_tunggal
                        if task_obj.realisasi_integritas_hukuman_sedang:
                            lookup_nilai_obj = lookup_nilai_pool.search(
                                                                       [('kategori_integritas', '=', 'hukuman_sedang'),
                                                                        ('active', '=', True),
                                                                        ('tipe', '=', 'integritas')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                            if nilai_hukuman_berat == 0 and lookup_nilai:
                                nilai_hukuman_sedang = lookup_nilai.nilai_tunggal
                        if task_obj.realisasi_integritas_hukuman_ringan:
                            lookup_nilai_obj = lookup_nilai_pool.search(
                                                                       [('kategori_integritas', '=', 'hukuman_ringan'),
                                                                        ('active', '=', True),
                                                                        ('tipe', '=', 'integritas')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                if nilai_hukuman_berat == 0 and nilai_hukuman_sedang == 0:
                                    nilai_hukuman_ringan = lookup_nilai.nilai_tunggal
                        nilai_hukuman_disiplin = nilai_hukuman_ringan + nilai_hukuman_sedang + nilai_hukuman_berat

                    # print "Nilai Integritas : ", nilai_integritas, " Dan  ", nilai_hukuman_disiplin, " -"
                    if nilai_integritas > 100:
                        nilai_integritas = 100;
                    # nilai_integritas = nilai_integritas/10
                    nilai_integritas = nilai_hukuman_disiplin + nilai_integritas
                    # print "Total Nilai Integritas : ", nilai_integritas
                    if nilai_integritas > 100:
                        nilai_integritas = 100;
                    # Kerja Sama
                    kerjasama = 0
                    nilai_kerjasama_lainlain = nilai_kerjasama_atasan = nilai_kerjasama_kepalaopd = nilai_kerjasama_gubernur = nilai_kerjasama_presiden = 0
                    if task_obj.realisasi_kerjasama_atasan:
                        lookup_nilai_obj = lookup_nilai_pool.search([('kategori_kerjasama', '=', 'atasan'),
                                                                             ('active', '=', True),
                                                                             ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_kerjasama = lookup_nilai.nilai_tunggal
                            kerjasama += 1
                    if task_obj.realisasi_kerjasama_nasional:
                        lookup_nilai_obj = lookup_nilai_pool.search([('kategori_kerjasama', '=', 'nasional'),
                                                                             ('active', '=', True),
                                                                             ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            if task_obj.realisasi_kerjasama_atasan:
                                nilai_kerjasama = nilai_kerjasama + lookup_nilai.nilai_tambahan
                            else:
                                nilai_kerjasama = lookup_nilai.nilai_tunggal
                            kerjasama += 1
                    if task_obj.realisasi_kerjasama_gubernur:
                        lookup_nilai_obj = lookup_nilai_pool.search([('kategori_kerjasama', '=', 'provinsi'),
                                                                             ('active', '=', True),
                                                                             ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            if kerjasama != 0:
                                nilai_kerjasama = nilai_kerjasama + lookup_nilai.nilai_tambahan
                            else:
                                nilai_kerjasama = lookup_nilai.nilai_tunggal
                            kerjasama += 1
                    if task_obj.realisasi_kerjasama_kepalaopd:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_kerjasama', '=', 'perangkat_daerah'),
                                                                    ('active', '=', True), ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            if kerjasama != 0:
                                nilai_kerjasama = nilai_kerjasama + lookup_nilai.nilai_tambahan
                            else:
                                nilai_kerjasama = lookup_nilai.nilai_tunggal
                            kerjasama += 1

                    if task_obj.realisasi_kerjasama_rapat_atasan:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_kerjasama', '=', 'rapat_atasan'),
                                                                    ('active', '=', True), ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_kerjasama = nilai_kerjasama + lookup_nilai.nilai_tambahan
                            kerjasama += 1
                    if task_obj.realisasi_kerjasama_rapat_perangkat_daerah:
                        lookup_nilai_obj = lookup_nilai_pool.search([
                            ('kategori_kerjasama', '=', 'rapat_perangkat_daerah'), ('active', '=', True),
                            ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_kerjasama = nilai_kerjasama + lookup_nilai.nilai_tambahan
                            kerjasama += 1
                    if task_obj.realisasi_kerjasama_rapat_provinsi:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_kerjasama', '=', 'rapat_provinsi'),
                                                                    ('active', '=', True), ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_kerjasama = nilai_kerjasama + lookup_nilai.nilai_tambahan
                            kerjasama += 1
                    if task_obj.realisasi_kerjasama_rapat_nasional:
                        lookup_nilai_obj = lookup_nilai_pool.search(
                                                                   [('kategori_kerjasama', '=', 'rapat_nasional'),
                                                                    ('active', '=', True), ('tipe', '=', 'kerjasama')])
                        if lookup_nilai_obj:
                            lookup_nilai = lookup_nilai_obj[0]
                            nilai_kerjasama = nilai_kerjasama + lookup_nilai.nilai_tambahan
                            kerjasama += 1

                    # print "Nilai kerjasama : ", nilai_kerjasama, " Dari ", kerjasama, " Aspek"
                    if nilai_kerjasama > 100:
                        nilai_kerjasama = 100;

                        # Kepemimpinan

                    kepemimpinan = 0
                    nilai_kepemimpinan_lainlain = nilai_kepemimpinan_atasan = nilai_kepemimpinan_kepalaopd = nilai_kepemimpinan_gubernur = nilai_kepemimpinan_presiden = 0
                    if job_type in ('struktural'):
                        if task_obj.realisasi_kepemimpinan_atasan:
                            lookup_nilai_obj = lookup_nilai_pool.search(
                                                                       [('kategori_kepemimpinan', '=', 'unitkerja'),
                                                                        ('active', '=', True),
                                                                        ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                nilai_kepemimpinan = lookup_nilai.nilai_tunggal
                                kepemimpinan += 1
                        if task_obj.realisasi_kepemimpinan_nasional:
                            lookup_nilai_obj = lookup_nilai_pool.search(
                                                                       [('kategori_kepemimpinan', '=', 'nasional'),
                                                                        ('active', '=', True),
                                                                        ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                if task_obj.realisasi_kepemimpinan_atasan:
                                    nilai_kepemimpinan = nilai_kepemimpinan + lookup_nilai.nilai_tambahan
                                else:
                                    nilai_kepemimpinan = lookup_nilai.nilai_tunggal
                                kepemimpinan += 1
                        if task_obj.realisasi_kepemimpinan_gubernur:
                            lookup_nilai_obj = lookup_nilai_pool.search(
                                                                       [('kategori_kepemimpinan', '=', 'provinsi'),
                                                                        ('active', '=', True),
                                                                        ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                if kepemimpinan != 0:
                                    nilai_kepemimpinan = nilai_kepemimpinan + lookup_nilai.nilai_tambahan
                                else:
                                    nilai_kepemimpinan = lookup_nilai.nilai_tunggal
                                kepemimpinan += 1
                        if task_obj.realisasi_kepemimpinan_kepalaopd:
                            lookup_nilai_obj = lookup_nilai_pool.search([
                                ('kategori_kepemimpinan', '=', 'perangkat_daerah'), ('active', '=', True),
                                ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                if kepemimpinan != 0:
                                    nilai_kepemimpinan = nilai_kepemimpinan + lookup_nilai.nilai_tambahan
                                else:
                                    nilai_kepemimpinan = lookup_nilai.nilai_tunggal
                                kepemimpinan += 1
                        # if task_obj.realisasi_kepemimpinan_lainlain :
                        if task_obj.realisasi_kepemimpinan_narsum_unitkerja:
                            lookup_nilai_obj = lookup_nilai_pool.search([
                                ('kategori_kepemimpinan', '=', 'narsum_unitkerja'), ('active', '=', True),
                                ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                nilai_kepemimpinan = nilai_kepemimpinan + lookup_nilai.nilai_tambahan
                                kepemimpinan += 1
                        if task_obj.realisasi_kepemimpinan_narsum_perangkat_daerah:
                            lookup_nilai_obj = lookup_nilai_pool.search([
                                ('kategori_kepemimpinan', '=', 'narsum_perangkat_daerah'), ('active', '=', True),
                                ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                nilai_kepemimpinan = nilai_kepemimpinan + lookup_nilai.nilai_tambahan
                                kepemimpinan += 1
                        if task_obj.realisasi_kepemimpinan_narsum_provinsi:
                            lookup_nilai_obj = lookup_nilai_pool.search([
                                ('kategori_kepemimpinan', '=', 'narsum_provinsi'), ('active', '=', True),
                                ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                nilai_kepemimpinan = nilai_kepemimpinan + lookup_nilai.nilai_tambahan
                                kepemimpinan += 1
                        if task_obj.realisasi_kepemimpinan_narsum_nasional:
                            lookup_nilai_obj = lookup_nilai_pool.search([
                                ('kategori_kepemimpinan', '=', 'narsum_nasional'), ('active', '=', True),
                                ('tipe', '=', 'kepemimpinan')])
                            if lookup_nilai_obj:
                                lookup_nilai = lookup_nilai_obj[0]
                                nilai_kepemimpinan = nilai_kepemimpinan + lookup_nilai.nilai_tambahan
                                kepemimpinan += 1

                        # print "Nilai kepemimpinan : ", nilai_kepemimpinan, " Dari ", kepemimpinan, " Aspek"
                        if nilai_kepemimpinan > 100:
                            nilai_kepemimpinan = 100;

                    # print "nilai_orientasi_pelayanan =", nilai_orientasi_pelayanan
                    # print "nilai_integritas =", nilai_integritas
                    # print "nilai_komitment=", nilai_komitment
                    # print "nilai_disiplin=", nilai_disiplin
                    # print "nilai_kerjasama=", nilai_kerjasama
                    # print "nilai_kepemimpinan=", nilai_kepemimpinan
                    jumlah_perhitungan = nilai_orientasi_pelayanan + nilai_integritas + nilai_komitment + nilai_disiplin + nilai_kerjasama + nilai_kepemimpinan
                    if job_type in ('struktural'):
                        nilai_akhir = jumlah_perhitungan / 6
                    else:
                        nilai_akhir = jumlah_perhitungan / 5
                        # print "Hasil : ", jumlah_perhitungan, " -> ", nilai_akhir
                        # end if
            update_poin = {
                'nilai_akhir': nilai_akhir,
               # 'indeks_nilai': self.get_value_poin(ids, nilai_akhir),
                'jumlah_perhitungan': jumlah_perhitungan,
                'nilai_pelayanan': nilai_orientasi_pelayanan,
                'nilai_integritas': nilai_integritas,
                'nilai_komitmen': nilai_komitment,
                'nilai_disiplin': nilai_disiplin,
                'nilai_kerjasama': nilai_kerjasama,
                'nilai_kepemimpinan': nilai_kepemimpinan,

            }
            return update_poin;
        return False

    @api.one
    def set_tolak_penilaian(self):
        self.state = 'realisasi'

    @api.multi
    def action_tolak_penilaian(self):
        self.ensure_one()
        view_ref = self.env.ref('perilaku_kerja.action_tolak_perilaku_kerja_penilaian_popup_form_view')
        return {
            'name': _("Pengajuan Penilaian Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'perilaku.kerja.tolak.penilaian',
            'view_id': False,
            'context': self.env.context,
            'type': 'ir.actions.act_window',
            'target': 'new',
            'domain': '[]',
            'context': {
                'default_perilaku_kerja_id': self.id
            }
        }

    @api.multi
    def set_done(self):
        for perilaku_kerja in self:
            if not perilaku_kerja.is_inisiasi_komitmen:
                self.fill_lookup_inisiasi_perilaku_komitmen()
            perilaku_kerja.state = 'done'
            perilaku_kerja.do_task_poin_calculation()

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
        view_ref = self.env.ref('perilaku_kerja.action_tolak_perilaku_kerja_verifikasi_popup_form_view')
        return {
            'name': _("Pengajuan Verifikasi Ditolak"),
            'view_type': 'form',
            'view_mode': 'form,tree',
            'views': [(view_ref and view_ref.id or False, 'form')],
            'res_model': 'perilaku.kerja.tolak.verifikasi',
            'view_id': False,
            'context': self.env.context,
            'type': 'ir.actions.act_window',
            'target': 'new',
            'domain': '[]',
            'context': {
                'default_perilaku_kerja_id': self.id
            }
        }

    @api.one
    def set_recalculate(self):
        self.state = 'evaluated'

    def get_value_realisasi_or_target(self, target,realisasi, use_target_for_calculation):
        if use_target_for_calculation :
           return target
        return realisasi

    # Automation
    @api.one
    def fill_lookup_inisiasi_perilaku_komitmen(self):
        """ Lookup ke objek verifikasi_absen_pegawai  untuk isi data perilaku kategori komitmen"""
        lookup_pool = self.env['konfigurasi.perilaku.kerja']
        lookup_objs = lookup_pool.search([('periode_tahun', '=', self.periode_tahun),
                                        ('periode_bulan', '=', self.periode_bulan)])
        lookup_obj = lookup_objs and lookup_objs[0] or False
        if lookup_obj:
            vals = {
                        'realisasi_apel_pagi': lookup_obj.jumlah_apel_pagi or 0,
                        'realisasi_jumlah_hari_kerja': lookup_obj.jumlah_hari_kerja or 0,
                        'realisasi_jumlah_jam_kerja': lookup_obj.jumlah_jam_kerja or 0,
                        'realisasi_upacara_hari_besar': lookup_obj.jumlah_upacara_hari_besar or 0,
                        'is_inisiasi_komitmen' : True
            }
            self.write(vals)
        return True