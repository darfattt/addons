# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class AcuanPenilaian(models.Model):
    _name = "acuan.penilaian"
    _description = "Acuan Penilaian"

    # @api.one
    # @api.constrains('name')
    # def _check_unique_name_insensitive(self):
    #     model_ids = self.search([])
    #     all_names = [
    #                     model.name.lower().strip() for model in model_ids
    #                     if model.name and model.id != self.id
    #                 ]
    #     if self.name.lower().strip() in all_names:
    #         raise ValidationError(_('Nama Satuan Hitung Sudah Digunakan'))

    name = fields.Char(
        string='Nama',
        size=80,
        required=True,
    )
    kode = fields.Char(
        string='kode',
        size=25,
        required=True,
    )

    deskripsi = fields.Text(
        string="Deskripsi"
    )
    active = fields.Boolean(
        string="Active",
        default=True
    )
    kategori_nilai = fields.Selection([('fix', 'Fix'), ('threshold', 'Threshold')], "Kategori Penilaian")
    tipe = fields.Selection([('lain_lain', 'Lain-Lain'),
                              ('orientasi', 'Penilaian Perilaku Dari Sisi Orientasi'),
                              ('integritas', 'Penilaian Perilaku Dari Sisi Integritas'),
                              ('kerjasama', 'Penilaian Perilaku Dari Sisi Kerjasama'),
                              ('kepemimpinan', 'Penilaian Perilaku Dari Sisi Kepemimpinan'),
                              ('tugas_tambahan', 'Penilaian Perilaku Dari Sisi Tugas Tambahan'),
                              ('kreatifitas', 'Penilaian Perilaku Dari Sisi Kreatifitas'),
                             ('tkd', 'TKD'),
                              ], 'Tipe', required=True)

    kategori_integritas = fields.Selection([('lain_lain', 'Lain-Lain'),
                                             ('presiden', 'Presiden'),
                                             ('gubernur', 'Gubernur'),
                                             ('kepalaopd', 'Kepala Daerah'),
                                             ('atasan', 'Atasan Langsung'),
                                             ('pejabat_es1', 'Pejabat Eselon I'),
                                             ('pejabat_es2', 'Pejabat Eselon II'),
                                             ('pejabat_es3', 'Pejabat Eselon III'),
                                             ('pejabat_es4', 'Pejabat Eselon IV'),
                                             ('tidak_hukuman', 'Tidak Ada Hukuman'),
                                             ('hukuman_berat', 'Hukuman Berat'),
                                             ('hukuman_sedang', 'Hukuman Sedang'),
                                             ('hukuman_ringan', 'Hukuman Ringan'),
                                             ], 'Kategori Penilaian Integritas')

    kategori_kerjasama = fields.Selection([('lain_lain', 'Lain-Lain'),
                                            ('nasional', 'Panitia/tim/pokja Nasional'),
                                            ('provinsi', 'Panitia/tim/pokja Provinsi'),
                                            ('perangkat_daerah', 'Panitia/tim/pokja Perangkat Daerah'),
                                            ('atasan', 'Panitia/tim/pokja Unit Kerja Atasan Langsung'),
                                            ('rapat_atasan', 'Rapat kerja/brefing Unit Kerja Atasan langsung'),
                                            ('rapat_perangkat_daerah', 'Rapat kerja/brefing Perangkat Daerah'),
                                            ('rapat_provinsi', 'Rapat kerja/brefing Provinsi'),
                                            ('rapat_nasional', 'Rapat kerja/brefing Nasional'),
                                            ], 'Kategori Penilaian Kerjasama')

    kategori_kepemimpinan = fields.Selection([('lain_lain', 'Lain-Lain'),
                                               ('nasional', 'Panitia/tim/pokja Nasional'),
                                               ('provinsi', 'Panitia/tim/pokja Provinsi'),
                                               ('perangkat_daerah', 'Panitia/tim/pokja Perangkat Daerah'),
                                               ('unitkerja', 'Panitia/tim/pokja Unit Kerja'),
                                               ('narsum_unitkerja', 'Narasumber Kerja Atasan langsung'),
                                               ('narsum_perangkat_daerah', 'Narasumber Perangkat Daerah'),
                                               ('narsum_provinsi', 'Narasumber Provinsi'),
                                               ('narsum_nasional', 'Narasumber Nasional'),
                                               ], 'Kategori Penilaian Kepemimpinan')

    kategori_kreatifitas = fields.Selection([('lain_lain', 'Lain-Lain'),
                                              ('presiden', 'Presiden'),
                                              ('gubernur', 'Gubernur'),
                                              ('kepalaopd', 'Kepala Daerah')], 'Kategori Penilaian Kreatifitas')

    kategori_orientasi = fields.Selection([('ketepatan_laporan_spj', 'Ketepatan Laporan SPJ'),
                                            ('ketepatan_laporan_ukp4', 'Ketepatan Laporan UKP4'),
                                            ('efisiensi_biaya_operasional', 'Efisiensi Biaya Operasional'),
                                            ], 'Kategori Penilaian Orientasi')

    nilai_tunggal = fields.Float('Nilai Tunggal')
    nilai_tambahan = fields.Float('Nilai Tambahan')
    nilai_atas =  fields.Float('Nilai Batas Atas')
    nilai_bawah=  fields.Float('Nilai Batas Bawah')

    @api.one
    def get_selisih_batas_atas_bawah(self):
        if self.nilai_atas and self.nilai_bawah:
            return self.nilai_atas - self.nilai_bawah
        return 0