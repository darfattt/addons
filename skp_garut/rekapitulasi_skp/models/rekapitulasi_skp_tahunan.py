# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class RekapitulasiSKPTahunan(models.Model):
    _name = "rekapitulasi.skp.tahunan"
    _description = "Rekapitulasi SKP Tahunan"

    active = fields.Boolean(string='Active', default=True)
    periode_tahun = fields.Char(string='Periode Tahun', size=4, required=True, readonly=True,
                               )
    company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI)
    partner_id = fields.Many2one('res.partner', string="Data Pegawai", domain=lambda self: [('is_pegawai', '=', True)], )
    jabatan_id = fields.Many2one('jabatan', string="Jabatan", )
    tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    unit_kerja_id = fields.Many2one('unit.kerja', 'Unit Kerja', )
    golongan_id = fields.Many2one('golongan', 'Golongan', )
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', )
    pejabat_penilai_user_id = fields.Many2one('res.users', 'Pejabat Penilai')
    atasan_pejabat_penilai_user_id = fields.Many2one('res.users', 'Atasan Pejabat Penilai')
    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur')
    status_jumlah_kinerja_skp = fields.Char('Status jumlah kegiatan')
    jumlah_kinerja_skp_selesai = fields.Integer('Jumlah Kegiatan Selesai')
    jumlah_kinerja_skp = fields.Integer('Jumlah Kegiatan')
    nilai_kinerja_skp = fields.Float('Nilai Capaian SKP')
    nilai_persentase_kinerja_skp = fields.Float('Nilai Capaian SKP(%)')
    nilai_persentase_kinerja = fields.Float('Nilai Capaian SKP Dan Tgs Tambahan (%)')
    nilai_tugas_tambahan = fields.Float('Nilai Tugas Tambahan')
    nilai_kreatifitas = fields.Float('Nilai Kreatifitas')
    jumlah_perilaku = fields.Integer('Jumlah Perilaku Kerja')
    nilai_perilaku = fields.Float('Nilai Perilaku Kerja')
    nilai_persentase_perilaku = fields.Float('Nilai Perilaku Kerja (%)')
    nilai_kepemimpinan = fields.Float('Nilai Kepemimpinan')
    nilai_kerjasama = fields.Float('Nilai Kerjasama')
    nilai_integritas = fields.Float('Nilai Integritas')
    nilai_komitmen = fields.Float('Nilai Komitmen')
    nilai_disiplin = fields.Float('Nilai Disiplin')
    nilai_pelayanan = fields.Float('Nilai Pelayanan')
    nilai_total = fields.Float('Nilai Total')
    jumlah_total_perhitungan_skp = fields.Float('Jumlah Total Perhitungan')
    nilai_tkd = fields.Float('Nilai TKD')
    keterangan = fields.Text('Keterangan')
    riwayat_ids = fields.One2many('riwayat.rekapitulasi.skp.tahunan', 'rekapitulasi_skp_tahunan_id', string='Kinerja SKP', order='jabatan_id')
    indeks_nilai_skp = fields.Char('Indeks SKP',size=20)
    indeks_nilai_kepemimpinan = fields.Char('Indeks Kepemimpinan', size=20)
    indeks_nilai_kerjasama = fields.Char('Indeks Kerjasama', size=20)
    indeks_nilai_integritas = fields.Char('Indeks Integritas', size=20)
    indeks_nilai_komitmen = fields.Char('Indeks Komitmen', size=20)
    indeks_nilai_disiplin = fields.Char('Indeks Disiplin', size=20)
    indeks_nilai_pelayanan = fields.Char('Indeks Pelayanan', size=20)
    indeks_nilai_total = fields.Char('Indeks Total', size=20)

    @api.one
    def perhitungan_rekapitulasi_kinerja_skp(self):
        print 'rekap : perhitungan_rekapitulasi_kinerja_skp'
        persentase_kinerja_skp = 0.0;
        konfigurasi_ids = self.env['konfigurasi.skp'].search([('kode', '=', 'persentase.skp'), ('active', '=', True),('tipe', '=', 'nilai')])
        if konfigurasi_ids:
            persentase_kinerja_skp = konfigurasi_ids[0].nilai_float
        rekap = self;
        if rekap:
            periode_tahun = rekap.periode_tahun
            partner_obj = rekap.partner_id
            kinerja_skp_tahunan_pool = self.env['kinerja.skp.tahunan']

            kinerja_skp_tahunan_ids = kinerja_skp_tahunan_pool.search([('partner_id','=',partner_obj.id),
                                                                       ('jabatan_id', '=', partner_obj.jabatan_id.id),
                                                                        ('periode_tahun', '=', periode_tahun),
                                                                       ('state', 'in', ('confirm','closed'))])
            jumlah_kinerja_skp_selesai =0
            jumlah_kinerja_skp = 0
            status_kinerja_skp = '0/0';
            jumlah_total_nilai_akhir = 0.0
            nilai_kinerja_skp = 0.0
            nilai_persentase_kinerja_skp = 0
            jumlah_total_perhitungan_skp = 0
            for kinerja_skp in kinerja_skp_tahunan_ids:
                if kinerja_skp.state_realisasi == 'done' :
                    jumlah_kinerja_skp_selesai+=1
                    jumlah_total_nilai_akhir += kinerja_skp.nilai_akhir
                    jumlah_total_perhitungan_skp += kinerja_skp.jumlah_perhitungan
                jumlah_kinerja_skp+=1
            riwayat_pool = self.env['riwayat.rekapitulasi.skp.tahunan']
            riwayat_ids = riwayat_pool.search([('partner_id', '=', partner_obj.id),
                                ('jabatan_id', '=', partner_obj.jabatan_id.id),
                                ('rekapitulasi_skp_tahunan_id', '=', self.id)])
            riwayat_obj = None
            if not riwayat_ids:
                riwayat_obj = self.construct_riwayat(self,partner_obj)
            else :
                riwayat_obj = riwayat_ids[0]

            if jumlah_kinerja_skp > 0 :
                if jumlah_kinerja_skp_selesai == jumlah_kinerja_skp :
                    status_kinerja_skp = 'Semua Kegiatan Selesai'
                else:
                    status_kinerja_skp = str(jumlah_kinerja_skp_selesai) + ' / ' +str(jumlah_kinerja_skp)
                if jumlah_total_nilai_akhir > 0 :
                    nilai_kinerja_skp = float(jumlah_total_nilai_akhir) / float(jumlah_kinerja_skp)
                    jumlah_total_perhitungan_skp = float(jumlah_total_perhitungan_skp) / float(jumlah_kinerja_skp)
                    print "nilai_kinerja_skp : ",nilai_kinerja_skp
                    print "persentase_kinerja_skp : ",persentase_kinerja_skp
                    nilai_persentase_kinerja_skp = float(nilai_kinerja_skp) * float(persentase_kinerja_skp)
            print "jumlah_kinerja_skp ",jumlah_kinerja_skp
            print "jumlah_kinerja_skp_selesai ", jumlah_kinerja_skp_selesai
            print "jumlah_total_perhitungan_skp ", jumlah_total_perhitungan_skp
            print "jumlah_total_nilai_akhir ", jumlah_total_nilai_akhir
            print "nilai_kinerja_skp ", nilai_kinerja_skp
            print "nilai_persentase_kinerja_skp",nilai_persentase_kinerja_skp

            riwayat_obj.jumlah_kinerja_skp = jumlah_kinerja_skp
            riwayat_obj.jumlah_kinerja_skp_selesai = jumlah_kinerja_skp_selesai
            riwayat_obj.status_jumlah_kinerja_skp = status_kinerja_skp
            #riwayat_obj.nilai_kreatifitas = nilai_kreatifitas
            # riwayat_obj.nilai_tugas_tambahan = nilai_tugas_tambahan
            riwayat_obj.nilai_kinerja_skp = nilai_kinerja_skp
            riwayat_obj.nilai_persentase_kinerja_skp = nilai_persentase_kinerja_skp
            riwayat_obj.jumlah_total_perhitungan_skp = jumlah_total_perhitungan_skp
            riwayat_obj.nilai_persentase_kinerja = nilai_persentase_kinerja_skp + riwayat_obj.nilai_tugas_tambahan + riwayat_obj.nilai_kreatifitas
            riwayat_obj.nilai_total = nilai_persentase_kinerja_skp
            riwayat_obj.indeks_nilai_skp = self.get_indeks_nilai(riwayat_obj.nilai_kinerja_skp)
            print "riwayat_obj.indeks_nilai_skp : ", self.indeks_nilai_skp

            self.calculate()

    def calculate(self):
        total_jabatan = 0
        total_jumlah_kinerja_skp = 0
        total_jumlah_kinerja_skp_selesai = 0
        total_nilai_kreatifitas = 0
        total_nilai_tugas_tambahan = 0
        total_nilai_kinerja_skp = 0
        total_nilai_persentase_kinerja_skp = 0
        total_jumlah_total_perhitungan_skp = 0
        for riwayat in self.riwayat_ids:
            total_jumlah_kinerja_skp += riwayat.jumlah_kinerja_skp
            total_jumlah_kinerja_skp_selesai += riwayat.jumlah_kinerja_skp_selesai
            total_nilai_kreatifitas += riwayat.nilai_kreatifitas
            total_nilai_tugas_tambahan += riwayat.nilai_tugas_tambahan
            total_nilai_kinerja_skp += riwayat.nilai_kinerja_skp
            total_nilai_persentase_kinerja_skp += riwayat.nilai_persentase_kinerja_skp
            total_jumlah_total_perhitungan_skp += riwayat.jumlah_total_perhitungan_skp
            total_jabatan += 1
            self.unit_kerja_id = riwayat.unit_kerja_id.id
            self.jabatan_id = riwayat.jabatan_id.id
            self.golongan_id = riwayat.golongan_id.id
            self.tipe_jabatan = riwayat.tipe_jabatan


        print "total_jumlah_kinerja_skp ", total_jumlah_kinerja_skp
        print "total_jumlah_kinerja_skp_selesai ", total_jumlah_kinerja_skp_selesai
        print "total_nilai_kinerja_skp ", total_nilai_kinerja_skp
        print "total_jumlah_total_perhitungan_skp ", total_jumlah_total_perhitungan_skp
        print "total_nilai_persentase_kinerja_skp", total_nilai_persentase_kinerja_skp
        self.jumlah_kinerja_skp = float(total_jumlah_kinerja_skp) / float(total_jabatan)
        self.jumlah_kinerja_skp_selesai = float(total_jumlah_kinerja_skp_selesai) / float(total_jabatan)
        self.nilai_kinerja_skp = float(total_nilai_kinerja_skp) / float(total_jabatan)
        self.nilai_persentase_kinerja_skp = float(total_nilai_persentase_kinerja_skp) / float(total_jabatan)
        self.jumlah_total_perhitungan_skp = float(total_jumlah_total_perhitungan_skp) / float(total_jabatan)
        total_nilai_kreatifitas = total_nilai_kreatifitas/total_jabatan
        total_nilai_tugas_tambahan = total_nilai_tugas_tambahan / total_jabatan
        total_nilai_persentase_kinerja = self.nilai_persentase_kinerja_skp + total_nilai_kreatifitas + total_nilai_tugas_tambahan
        self.nilai_tugas_tambahan = total_nilai_tugas_tambahan
        self.nilai_kreatifitas = total_nilai_kreatifitas
        self.nilai_persentase_kinerja = total_nilai_persentase_kinerja
        self.nilai_total = total_nilai_persentase_kinerja + self.nilai_persentase_perilaku
        self.indeks_nilai_skp = self.get_indeks_nilai(self.nilai_persentase_kinerja)
        self.indeks_nilai_total = self.get_indeks_nilai(self.nilai_total)

    @api.one
    def perhitungan_rekapitulasi_tugas_tambahan_dan_kreatifitas(self):
        print 'perhitungan_rekapitulasi_tugas_tambahan_dan_kreatifitas'
        if self:
            periode_tahun = self.periode_tahun
            partner_obj = self.partner_id
            tugas_tambahan_dan_kreatifitas_ids = self.env['tugas.tambahan.kreatifitas.thn'].search([('partner_id', '=', partner_obj.id),
                                                                       ('jabatan_id', '=', partner_obj.jabatan_id.id),
                                                                       ('periode_tahun', '=', periode_tahun),
                                                                       ('state', 'in',('done','evaluted'))  ])
            nilai_tugas_tambahan = 0.0
            nilai_kreatifitas = 0.0
            if tugas_tambahan_dan_kreatifitas_ids :
                tugas_tambahan_dan_kreatifitas = tugas_tambahan_dan_kreatifitas_ids[0]
                nilai_tugas_tambahan = tugas_tambahan_dan_kreatifitas.nilai_tambahan
                nilai_kreatifitas = tugas_tambahan_dan_kreatifitas.nilai_kreatifitas
                riwayat_pool = self.env['riwayat.rekapitulasi.skp.tahunan']
                riwayat_ids = riwayat_pool.search([('partner_id', '=', partner_obj.id),
                                                   ('jabatan_id', '=', partner_obj.jabatan_id.id),
                                                   ('rekapitulasi_skp_tahunan_id', '=', self.id)])
                riwayat_obj = None
                if not riwayat_ids:
                    riwayat_obj = self.construct_riwayat(self, partner_obj)
                else:
                    riwayat_obj = riwayat_ids[0]

                if riwayat_obj and (nilai_tugas_tambahan > 0 or nilai_kreatifitas > 0):
                    riwayat_obj.nilai_tugas_tambahan = nilai_tugas_tambahan
                    riwayat_obj.nilai_kreatifitas = nilai_kreatifitas
                    riwayat_obj.nilai_persentase_kinerja = riwayat_obj.nilai_persentase_kinerja_skp + nilai_tugas_tambahan + nilai_kreatifitas
                    riwayat_obj.nilai_total = riwayat_obj.nilai_persentase_kinerja_skp
                    riwayat_obj.indeks_nilai_skp = self.get_indeks_nilai(riwayat_obj.nilai_kinerja_skp)
                    print "riwayat_obj.indeks_nilai_skp : ", self.indeks_nilai_skp

                    self.calculate()

    @api.one
    def perhitungan_rekapitulasi_perilaku_kerja(self):
        print 'perhitungan_rekapitulasi_perilaku_kerja.....'
        persentase_perilaku_kerja = 0.0;
        konfigurasi_ids = self.env['konfigurasi.skp'].search(
            [('kode', '=', 'persentase.perilaku'), ('active', '=', True), ('tipe', '=', 'nilai')])
        if konfigurasi_ids:
            persentase_perilaku_kerja = konfigurasi_ids[0].nilai_float
        if self:
            periode_tahun = self.periode_tahun
            partner_obj = self.partner_id
            perilaku_kerja_pool = self.env['perilaku.kerja']

            perilaku_kerja_ids = perilaku_kerja_pool.search([('partner_id', '=', partner_obj.id),
                                                             ('state', 'in', ('done', 'evaluted')),
                                                             ('periode_tahun', '=', periode_tahun)])
            print 'perilaku_kerja_ids.... ', perilaku_kerja_ids
            total_nilai_perilaku = 0
            total_nilai_pelayanan= 0
            total_nilai_integritas= 0
            total_nilai_komitmen=0
            total_nilai_disiplin=0
            total_nilai_kerjasama=0
            total_nilai_kepemimpinan=0
            for perilaku_kerja in perilaku_kerja_ids :
                total_nilai_perilaku += perilaku_kerja.nilai_akhir
                total_nilai_pelayanan +=  perilaku_kerja.nilai_pelayanan
                total_nilai_integritas += perilaku_kerja.nilai_integritas
                total_nilai_komitmen += perilaku_kerja.nilai_komitmen
                total_nilai_disiplin += perilaku_kerja.nilai_disiplin
                total_nilai_kerjasama += perilaku_kerja.nilai_kerjasama
                total_nilai_kepemimpinan += perilaku_kerja.nilai_kepemimpinan

            self.jumlah_perilaku = 12
            self.nilai_pelayanan = total_nilai_pelayanan / self.jumlah_perilaku
            self.nilai_integritas = total_nilai_integritas / self.jumlah_perilaku
            self.nilai_komitmen = total_nilai_komitmen / self.jumlah_perilaku
            self.nilai_disiplin = total_nilai_disiplin  / self.jumlah_perilaku
            self.nilai_kerjasama = total_nilai_kerjasama / self.jumlah_perilaku
            self.nilai_kepemimpinan = total_nilai_kepemimpinan / self.jumlah_perilaku
            self.nilai_perilaku = total_nilai_perilaku / self.jumlah_perilaku
            nilai_persentase_perilaku = (total_nilai_perilaku / self.jumlah_perilaku) * persentase_perilaku_kerja
            print 'total_nilai_perilaku ', total_nilai_perilaku
            self.nilai_persentase_perilaku = nilai_persentase_perilaku
            nilai_total = self.nilai_persentase_kinerja + nilai_persentase_perilaku
            self.nilai_total = nilai_total
            self.indeks_nilai_pelayanan = self.get_indeks_nilai(self.nilai_pelayanan)
            self.indeks_nilai_disiplin = self.get_indeks_nilai(self.nilai_disiplin)
            self.indeks_nilai_komitmen = self.get_indeks_nilai(self.nilai_komitmen)
            self.indeks_nilai_integritas = self.get_indeks_nilai(self.nilai_integritas)
            self.indeks_nilai_kerjasama = self.get_indeks_nilai(self.nilai_kerjasama)
            self.indeks_nilai_kepemimpinan = self.get_indeks_nilai(self.nilai_kepemimpinan)
            self.indeks_nilai_total = self.get_indeks_nilai(nilai_total)

    @api.model
    def get_rekapitulasi_skp_tahunan(self,periode_tahun,partner_obj):
        print 'get rekapitulasi skp tahunan'
        rekapitulasi_skp_ids = self.search([('partner_id','=',partner_obj.id),
                     ('periode_tahun', '=', periode_tahun)])
        print 'rekapitulasi_skp_ids ',rekapitulasi_skp_ids
        if rekapitulasi_skp_ids and len(rekapitulasi_skp_ids) > 0 :
            return  rekapitulasi_skp_ids[0]
        rekap_skp_data = {
            'periode_tahun': periode_tahun,
            'partner_id': partner_obj.id,
            'company_id': partner_obj.company_id.id,
            'unit_kerja_id': partner_obj.unit_kerja_id.id,
            'user_id': partner_obj.user_id.id,
            'pejabat_penilai_user_id': partner_obj.pejabat_penilai_partner_id.user_id.id,
            'atasan_pejabat_penilai_user_id': partner_obj.atasan_pejabat_penilai_partner_id.user_id.id,
            'verifikatur_user_id': partner_obj.company_id.verifikatur_user_id.id
        }
        result_rekap_skp =  self.create(rekap_skp_data)
        riwayat_pool = self.env['riwayat.rekapitulasi.skp.tahunan']
        riwayat_data = self.construct_riwayat(result_rekap_skp,partner_obj)
        riwayat_pool.create(riwayat_data)
        return result_rekap_skp;

    def construct_riwayat(self,rekap,partner_obj):
        riwayat_data = {}
        pejabat_penilai = partner_obj.pejabat_penilai_partner_id
        atasan_pejabat_penilai = partner_obj.atasan_pejabat_penilai_partner_id
        riwayat_data = {
            'rekapitulasi_skp_tahunan_id': rekap.id,
            'partner_id': partner_obj.id,
            'company_id': partner_obj.company_id.id,
            'jabatan_id': partner_obj.jabatan_id.id,
            'unit_kerja_id': partner_obj.unit_kerja_id.id,
            'golongan_id': partner_obj.golongan_id.id,
            'user_id': partner_obj.user_id.id,
            'pejabat_penilai_user_id': partner_obj.pejabat_penilai_partner_id.user_id.id,
            'atasan_pejabat_penilai_user_id': partner_obj.atasan_pejabat_penilai_partner_id.user_id.id,
            'verifikatur_user_id': partner_obj.company_id.verifikatur_user_id.id,
            'pejabat_penilai_company_id': pejabat_penilai.company_id.id,
            'pejabat_penilai_partner_id': pejabat_penilai.id,
            'pejabat_penilai_jabatan_id': pejabat_penilai.jabatan_id.id,
            'pejabat_penilai_tipe_jabatan': pejabat_penilai.tipe_jabatan,
            'pejabat_penilai_unit_kerja_id': pejabat_penilai.unit_kerja_id.id,
            'pejabat_penilai_golongan_id': pejabat_penilai.golongan_id.id,
            'atasan_pejabat_penilai_company_id': atasan_pejabat_penilai.company_id.id,
            'atasan_pejabat_penilai_partner_id': atasan_pejabat_penilai.id,
            'atasan_pejabat_penilai_jabatan_id': atasan_pejabat_penilai.jabatan_id.id,
            'atasan_pejabat_penilai_tipe_jabatan': atasan_pejabat_penilai.tipe_jabatan,
            'atasan_pejabat_penilai_unit_kerja_id': atasan_pejabat_penilai.unit_kerja_id.id,
            'atasan_pejabat_penilai_golongan_id': atasan_pejabat_penilai.golongan_id.id,
        }

        return riwayat_data;

    @api.model
    def get_indeks_nilai(self,nilai):
        ret_val = ''
        lookup_nilai_pool = self.env['acuan.penilaian']
        lookup_nilai_ids = lookup_nilai_pool.search([('kategori_nilai', '=', 'threshold'), ('active', '=', True),
                                                    ('tipe', '=', 'lain_lain')
                                                       , ('kode', 'in', (
                                                            'index_nilai_a', 'index_nilai_b', 'index_nilai_c', 'index_nilai_d',
                                                            'index_nilai_e'))
                                                       , ('nilai_bawah', '<=', nilai), ('nilai_atas', '>=', nilai)])
        if lookup_nilai_ids:
            lookup_nilai_obj = lookup_nilai_ids[0]
            ret_val = lookup_nilai_obj.name

        return ret_val