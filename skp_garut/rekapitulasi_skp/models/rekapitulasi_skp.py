# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class RekapitulasiSKP(models.Model):
    _name = "rekapitulasi.skp"
    _description = "Rekapitulasi SKP"

    active = fields.Boolean(string='Active', default=True)
    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True, readonly=True,
                               )
    periode_bulan = fields.Selection(kinerja_skp_constant.PERIODE_BULAN, string='Periode Bulan')

    company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI)
    partner_id = fields.Many2one('res.partner', string="Data Pegawai", domain=lambda self: [('is_pegawai', '=', True)],
                                 )
    jabatan_id = fields.Many2one('jabatan', string="Jabatan", )
    tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', )
    pejabat_penilai_user_id = fields.Many2one('res.users', 'Pejabat Penilai')
    atasan_pejabat_penilai_user_id = fields.Many2one('res.users', 'Atasan Pejabat Penilai')
    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur')
    unit_kerja_id = fields.Many2one('unit.kerja', 'Unit Kerja', )
    status_jumlah_kinerja_skp = fields.Char('Status jumlah kegiatan')
    jumlah_kinerja_skp_selesai = fields.Integer('Jumlah Kegiatan Selesai')
    jumlah_kinerja_skp = fields.Integer('Jumlah Kegiatan')
    jumlah_perilaku = fields.Integer('Jumlah Perilaku Kerja')
    nilai_kinerja_skp = fields.Float('Nilai Kinerja SKP')
    nilai_persentase_kinerja_skp = fields.Float('Nilai Kinerja SKP(%)')
    nilai_persentase_kinerja = fields.Float('Nilai Kinerja SKP Dan Tgs Tambahan (%)')
    nilai_perilaku = fields.Float('Nilai Perilaku Kerja')
    nilai_persentase_perilaku = fields.Float('Nilai Perilaku Kerja (%)')
    nilai_tugas_tambahan = fields.Float('Nilai Tugas Tambahan')
    nilai_kreatifitas = fields.Float('Nilai Kreatifitas')
    nilai_kepemimpinan = fields.Float('Nilai Kepemimpinan')
    nilai_kerjasama = fields.Float('Nilai Kerjasama')
    nilai_integritas = fields.Float('Nilai Integritas')
    nilai_komitmen = fields.Float('Nilai Komitmen')
    nilai_disiplin = fields.Float('Nilai Disiplin')
    nilai_pelayanan = fields.Float('Nilai Pelayanan')
    nilai_total = fields.Float('Nilai Total')
   #nilai_akhir = fields.Float('Nilai')
    nilai_tkd = fields.Float('Nilai TKD')
    keterangan = fields.Text('Keterangan')

    @api.one
    def perhitungan_rekapitulasi_kinerja_skp(self):
        persentase_kinerja_skp = 0.0;
        nilai_tugas_tambahan = 0
        nilai_kreatifitas = 0
        konfigurasi_ids = self.env['konfigurasi.skp'].search([('kode', '=', 'persentase.skp'), ('active', '=', True),('tipe', '=', 'nilai')])
        if konfigurasi_ids:
            persentase_kinerja_skp = konfigurasi_ids[0].nilai_float
        rekap = self;
        if rekap:
            periode_bulan = rekap.periode_bulan
            periode_tahun = rekap.periode_tahun
            partner_obj = rekap.partner_id
            kinerja_skp_bulanan_pool = self.env['kinerja.skp.bulanan']

            kinerja_skp_bulanan_ids = kinerja_skp_bulanan_pool.search([('partner_id','=',partner_obj.id),
                                                                       ('jabatan_id', '=', partner_obj.jabatan_id.id),
                                             ('periode_bulan', '=', periode_bulan),
                                             ('periode_tahun', '=', periode_tahun)])
            jumlah_kinerja_skp_selesai =0
            jumlah_kinerja_skp = 0
            status_kinerja_skp = '0/0';
            nilai_total_kinerja_skp = 0.0
            nilai_kinerja_skp = 0.0
            nilai_persentase_kinerja_skp = 0
            for kinerja_skp in kinerja_skp_bulanan_ids:
                if kinerja_skp.kinerja_skp_tahunan_id and kinerja_skp.kinerja_skp_tahunan_id.state=='confirm':
                    if kinerja_skp.state == 'done' :
                        jumlah_kinerja_skp_selesai+=1
                        nilai_total_kinerja_skp += kinerja_skp.nilai_akhir
                    jumlah_kinerja_skp+=1

            if jumlah_kinerja_skp > 0 :
                if jumlah_kinerja_skp_selesai == jumlah_kinerja_skp :
                    status_kinerja_skp = 'Semua Kegiatan Selesai'
                else:
                    status_kinerja_skp = str(jumlah_kinerja_skp_selesai) + ' / ' +str(jumlah_kinerja_skp)
                if nilai_total_kinerja_skp > 0 :
                    nilai_kinerja_skp = float(nilai_total_kinerja_skp) / float(jumlah_kinerja_skp)
                    nilai_persentase_kinerja_skp = nilai_kinerja_skp * persentase_kinerja_skp
                    nilai_kreatifitas = self.nilai_kreatifitas
                    nilai_tugas_tambahan = self.nilai_tugas_tambahan

            self.jumlah_kinerja_skp = jumlah_kinerja_skp
            self.jumlah_kinerja_skp_selesai = jumlah_kinerja_skp_selesai
            self.status_jumlah_kinerja_skp = status_kinerja_skp
            self.nilai_kreatifitas = nilai_kreatifitas
            self.nilai_tugas_tambahan = nilai_tugas_tambahan
            self.nilai_kinerja_skp = nilai_kinerja_skp
            self.nilai_persentase_kinerja_skp = nilai_persentase_kinerja_skp
            self.nilai_persentase_kinerja = nilai_persentase_kinerja_skp + nilai_tugas_tambahan + nilai_kreatifitas
            self.nilai_total = nilai_persentase_kinerja_skp + self.nilai_persentase_perilaku
            self.hitung_tkd(self.nilai_total, (self.nilai_kinerja_skp+nilai_tugas_tambahan+nilai_kreatifitas), self.nilai_perilaku)

    @api.one
    def perhitungan_rekapitulasi_perilaku_kerja(self):
        print 'perhitungan_rekapitulasi_perilaku_kerja.....'
        persentase_perilaku_kerja = 0.0;
        konfigurasi_ids = self.env['konfigurasi.skp'].search(
            [('kode', '=', 'persentase.perilaku'), ('active', '=', True),('tipe', '=', 'nilai')])
        if konfigurasi_ids:
            persentase_perilaku_kerja = konfigurasi_ids[0].nilai_float
        if self:
            periode_bulan = self.periode_bulan
            periode_tahun = self.periode_tahun
            partner_obj = self.partner_id
            perilaku_kerja_pool = self.env['perilaku.kerja']

            perilaku_kerja_ids = perilaku_kerja_pool.search([('partner_id', '=', partner_obj.id),
                                                             ('jabatan_id', '=', partner_obj.jabatan_id.id),
                                                             ('periode_bulan', '=', periode_bulan),
                                                             ('periode_tahun', '=', periode_tahun)
                                                             ])
            print 'perilaku_kerja_ids.... ',perilaku_kerja_ids
            if perilaku_kerja_ids:
                perilaku_kerja = perilaku_kerja_ids[0]
                nilai_perilaku =  perilaku_kerja.nilai_akhir
                print 'nilai_perilaku ',nilai_perilaku
                self.jumlah_perilaku = 1
                self.nilai_pelayanan = perilaku_kerja.nilai_pelayanan
                self.nilai_integritas = perilaku_kerja.nilai_integritas
                self.nilai_komitmen = perilaku_kerja.nilai_komitmen
                self.nilai_disiplin = perilaku_kerja.nilai_disiplin
                self.nilai_kerjasama = perilaku_kerja.nilai_kerjasama
                self.nilai_kepemimpinan = perilaku_kerja.nilai_kepemimpinan
                self.nilai_perilaku = nilai_perilaku
                nilai_persentase_perilaku = nilai_perilaku * persentase_perilaku_kerja
                self.nilai_persentase_perilaku = nilai_persentase_perilaku
                nilai_total =self.nilai_persentase_kinerja + nilai_persentase_perilaku
                nilai_tkd = 0
                self.nilai_total = nilai_total
                self.hitung_tkd(self.nilai_total, (self.nilai_kinerja_skp+self.nilai_tugas_tambahan+self.nilai_kreatifitas),self.nilai_perilaku)

    @api.one
    def perhitungan_rekapitulasi_tugas_tambahan_dan_kreatifitas(self):
        print 'perhitungan_rekapitulasi_tugas_tambahan_dan_kreatifitas'
        if self:
            periode_bulan = self.periode_bulan
            periode_tahun = self.periode_tahun
            partner_obj = self.partner_id
            tugas_tambahan_dan_kreatifitas_ids = self.env['tugas.tambahan.dan.kreatifitas'].search([('partner_id', '=', partner_obj.id),
                                                                       ('jabatan_id', '=', partner_obj.jabatan_id.id),
                                                                       ('periode_bulan', '=', periode_bulan),
                                                                       ('periode_tahun', '=', periode_tahun)])
            nilai_tugas_tambahan = 0.0
            nilai_kreatifitas = 0.0
            if tugas_tambahan_dan_kreatifitas_ids :
                tugas_tambahan_dan_kreatifitas = tugas_tambahan_dan_kreatifitas_ids[0]
                nilai_tugas_tambahan = tugas_tambahan_dan_kreatifitas.nilai_tugas_tambahan
                nilai_kreatifitas = tugas_tambahan_dan_kreatifitas.nilai_kreatifitas

            if nilai_tugas_tambahan > 0 or nilai_kreatifitas > 0:
                self.nilai_tugas_tambahan = nilai_tugas_tambahan
                self.nilai_kreatifitas = nilai_kreatifitas
                self.nilai_persentase_kinerja = self.nilai_persentase_kinerja_skp + nilai_tugas_tambahan + nilai_kreatifitas
                self.nilai_total = self.nilai_persentase_kinerja_skp + self.nilai_persentase_perilaku
                self.hitung_tkd(self.nilai_total, (self.nilai_kinerja_skp+nilai_tugas_tambahan+nilai_kreatifitas),self.nilai_perilaku)

    @api.one
    def hitung_tkd(self,nilai_total,nilai_persentase_kinerja_skp,nilai_persentase_perilaku):
        print 'hitung tkd...'
        konfigurasi_ids = self.env['konfigurasi.skp'].search(
            [('kode', '=', 'persentase.tkd'), ('active', '=', True), ('tipe', '=', 'nilai')])
        total_pencairan = 1
        if konfigurasi_ids:
            total_pencairan = konfigurasi_ids[0].nilai_float
        presentase_tkd =0
        lookup_nilai_ids = self.env['acuan.penilaian'].search([('kategori_nilai', '=', 'threshold'),
                                                     ('tipe', '=', 'tkd'),
                                                     ('nilai_bawah', '<=', nilai_total),
                                                     ('nilai_atas', '>=', nilai_total)
                                                     ])
        if lookup_nilai_ids:
            lookup_nilai = lookup_nilai_ids[0]
            presentase_tkd = lookup_nilai.nilai_tunggal
        else :
            raise ValidationError(
                _('Proses Tidak Dapat Dilanjutkan Karena Tidak Terdapat Konfigurasi Perhitungan TKD.'))

        persentase_perilaku_kerja = 0.0;
        konfigurasi_ids = self.env['konfigurasi.skp'].search(
            [('kode', '=', 'persentase.perilaku'), ('active', '=', True), ('tipe', '=', 'nilai')])
        if konfigurasi_ids:
            persentase_perilaku_kerja = konfigurasi_ids[0].nilai_float

        persentase_kinerja_skp = 0.0;
        konfigurasi_ids = self.env['konfigurasi.skp'].search(
            [('kode', '=', 'persentase.skp'), ('active', '=', True), ('tipe', '=', 'nilai')])
        if konfigurasi_ids:
            persentase_kinerja_skp = konfigurasi_ids[0].nilai_float

        tkd_yg_diterima = float(self.jabatan_id.tkd *total_pencairan)
        print 'total_pencairan : ',total_pencairan
        print 'tkd : ', self.jabatan_id.tkd
        print 'tkd_yg_diterima : ', tkd_yg_diterima
        print 'persentase_perilaku_kerja ', persentase_perilaku_kerja
        print 'persentase_kinerja_skp ', persentase_kinerja_skp
        print 'nilai_persentase_kinerja_skp ',nilai_persentase_kinerja_skp
        print 'nilai_persentase_perilaku ', nilai_persentase_perilaku

        tkd_skp = tkd_yg_diterima * (persentase_kinerja_skp)
        tkd_perilaku = tkd_yg_diterima * (persentase_perilaku_kerja)
        print 'tkd_skp ', tkd_skp
        print 'tkd_perilaku ', tkd_perilaku
        tkd_skp_yg_diterima = tkd_skp * (nilai_persentase_kinerja_skp/100)
        tkd_perilaku_yg_diterima = tkd_perilaku * (nilai_persentase_perilaku / 100)
        print 'tkd_skp_yg_diterima ', tkd_skp_yg_diterima
        print 'tkd_perilaku_yg_diterima ', tkd_perilaku_yg_diterima
        self.nilai_tkd = tkd_skp_yg_diterima + tkd_perilaku_yg_diterima

    @api.model
    def get_rekapitulasi_skp(self,periode_tahun,periode_bulan,partner_obj):
        print 'get rekapitulasi skp'
        rekapitulasi_skp_ids = self.search([('partner_id','=',partner_obj.id),
                     ('jabatan_id', '=', partner_obj.jabatan_id.id),
                     ('periode_bulan', '=', periode_bulan),
                     ('periode_tahun', '=', periode_tahun)])
        print 'rekapitulasi_skp_ids ',rekapitulasi_skp_ids
        if rekapitulasi_skp_ids and len(rekapitulasi_skp_ids) > 0 :
            return  rekapitulasi_skp_ids[0]
        rekap_skp_data = {
            'periode_bulan': periode_bulan,
            'periode_tahun': periode_tahun,
            'partner_id': partner_obj.id,
            'jabatan_id': partner_obj.jabatan_id.id,
            'company_id': partner_obj.company_id.id,
            'unit_kerja_id': partner_obj.unit_kerja_id.id,
            'user_id': partner_obj.user_id.id,
            'pejabat_penilai_user_id': partner_obj.pejabat_penilai_partner_id.user_id.id,
            'atasan_pejabat_penilai_user_id': partner_obj.atasan_pejabat_penilai_partner_id.user_id.id,
            'verifikatur_user_id': partner_obj.company_id.verifikatur_user_id.id
        }
        result_rekap_skp =  self.create(rekap_skp_data)
        print result_rekap_skp

        return result_rekap_skp;