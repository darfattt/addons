# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class RiwayatGolongan(models.Model):
    _name = "riwayat.golongan"
    _description = "Riwayat Kepangkatan"
    _order = "tanggal desc"

    name = fields.Char(
        string='No SK',
        size=100,
        required=True,
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    golongan_id = fields.Many2one(
        string='Golongan',
        comodel_name='golongan',
        required=True,
    )
    tanggal = fields.Date(
        string='TMT.Pangkat',
        required=True
    )
    jenis_sk = fields.Selection(
        [
            ('cpns', 'CPNS'),
            ('pns', 'PNS'),
            ('pangkat_golongan', 'Kenaikan Pangkat/Golongan')
        ],
        string='Jenis SK',
        required=True
    )

class RiwayatPendidikan(models.Model):
    _name = "riwayat.pendidikan"
    _description = "Riwayat Pendidikan"
    _order = "tahun_lulus desc"

    name = fields.Char(
        string='No Ijazah',
        size=100,
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    sekolah_id = fields.Many2one(
        string='Sekolah',
        comodel_name='sekolah',
        required=True,
    )
    jurusan_id = fields.Many2one(
        string='Jurusan',
        comodel_name='jurusan',
    )
    tingkat_pendidikan_id = fields.Many2one(
        string='Jenjang Pendidikan',
        comodel_name='tingkat.pendidikan',
        required=True,
    )
    tahun_lulus = fields.Integer(
        string='Tahun Lulus',
        size=4,
        required=True
    )
    ipk = fields.Float(
        string='IPK',
    )

class RiwayatHukumanDisiplin(models.Model):
    _name = "riwayat.hukuman.disiplin"
    _description = "Riwayat Hukuman Disiplin"
    _order = "tanggal desc"

    @api.one
    @api.constrains('tanggal', 'tanggal_akhir')
    def _check_date(self):
        if self.tanggal > self.tanggal_akhir:
            raise ValidationError(_('Tgl Akhir Hukuman Harus Lebih Besar atau Sama dengan TMT.Hukuman'))

    name = fields.Selection(
        [
            ('ringan', 'Ringan'),
            ('sedang', 'Sedang'),
            ('berat', 'Berat'),
        ],
        string='Jenis Hukuman Disiplin',
        required=True
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    tanggal = fields.Date(
        string='TMT.Hukuman',
        required=True
    )
    lama_waktu = fields.Integer(
        string='Lama Waktu (Bulan)'
    )
    tanggal_akhir = fields.Date(
        string='Tgl Akhir Hukuman',
        required=True
    )
    uraian = fields.Text(
        string='Uraian',
        required=True,
    )

class RiwayatJabatan(models.Model):
    _name = "riwayat.jabatan"
    _description = "Riwayat Jabatan"
    _order = "tanggal desc"

    name = fields.Char(
        string='No SK',
        size=100,
        required=False
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    tanggal = fields.Date(
        string='TMT.Jabatan',
        required=True
    )
    jabatan_id = fields.Many2one(
        string='Jabatan',
        comodel_name='jabatan',
        required=True
    )
    tipe_jabatan = fields.Selection(
        [
            ('struktural', 'Struktural'),
            ('jft', 'Jabatan Fungsional'),
            ('jfu', 'Pelaksana')
        ],
        string='Jenis Jabatan',
        required=False
    )
    eselon_id = fields.Many2one(
        string='Eselon',
        comodel_name='eselon',
        required=True
    )
    unit_kerja_id = fields.Many2one(
        string='Unit Kerja',
        comodel_name='unit.kerja',
        required=True
    )
    opd = fields.Char(
        string='SKPD/OPD',
        size=200,
        placeholder='Badan/Dinas .....'
    )
    instansi = fields.Char(
        string='Instansi',
        size=200,
        placeholder='Pemerintahan Provinsi/Daerah ....'
    )

class RiwayatDiklatKepemimpinan(models.Model):
    _name = "riwayat.diklat.kepemimpinan"
    _description = "Riwayat Diklat Kepemimpinan"
    _order = "tahun desc"

    name = fields.Char(
        string='Nama',
        size=500,
        required=True
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    tahun = fields.Integer(
        string='Tahun Lulus',
        size=4
    )
    tempat = fields.Char(
        string='Tempat',
        size=120
    )
    penyelenggara = fields.Char(
        string='Penyelenggara',
        size=320
    )
    tipe_diklat_id = fields.Many2one(
        string='Jenjang',
        comodel_name='tipe.diklat',
        domain=[('tipe_diklat','=','kepemimpinan')]
    )

class RiwayatDiklatFungsional(models.Model):
    _name = "riwayat.diklat.fungsional"
    _description = "Riwayat Diklat Fungsional"
    _order = "tahun desc"

    name = fields.Char(
        string='Nama',
        size=500,
        required=True
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    tahun = fields.Integer(
        string='Tahun Lulus',
        size=4
    )
    tempat = fields.Char(
        string='Tempat',
        size=120
    )
    penyelenggara = fields.Char(
        string='Penyelenggara',
        size=320
    )
    tipe_diklat_id = fields.Many2one(
        string='Jenjang',
        comodel_name='tipe.diklat',
        domain=[('tipe_diklat','=','fungsional')]
    )
class RiwayatDiklatTeknik(models.Model):
    _name = "riwayat.diklat.teknik"
    _description = "Riwayat Diklat Teknik"
    _order = "tahun desc"

    name = fields.Char(
        string='Nama',
        size=500,
        required=True
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    tahun = fields.Integer(
        string='Tahun Lulus',
        size=4
    )
    tempat = fields.Char(
        string='Tempat',
        size=120
    )
    penyelenggara = fields.Char(
        string='Penyelenggara',
        size=320
    )
    tipe_diklat_id = fields.Many2one(
        string='Jenjang',
        comodel_name='tipe.diklat',
        domain=[('tipe_diklat','=','teknik')]
    )

class RiwayatPenataran(models.Model):
    _name = "riwayat.penataran"
    _description = "Riwayat Penataran"
    _order = "tahun desc"

    name = fields.Char(
        string='Nama',
        size=500,
        required=True
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    tahun = fields.Integer(
        string='Tahun Lulus',
        size=4
    )
    tempat = fields.Char(
        string='Tempat',
        size=120
    )
    penyelenggara = fields.Char(
        string='Penyelenggara',
        size=320
    )

class RiwayatBidangKompetensi(models.Model):
    _name = "riwayat.bidang.kompetensi"
    _description = "Riwayat Bidang Kompetensi"
    _order = "tanggal desc"

    name = fields.Char(
        string='Nama',
        size=500,
        required=True
    )
    partner_id = fields.Many2one(
        string='Data Pegawai',
        comodel_name='res.partner',
        required=True,
    )
    tanggal = fields.Date(
        string='TMT.Kompetensi',
    )
    tipe_bidang_kompetensi_id = fields.Many2one(
        string='Bidang Kompetensi',
        comodel_name='tipe.bidang.kompetensi'
    )
    tipe_diklat_id = fields.Many2one(
        string='Jenjang',
        comodel_name='tipe.diklat',
        domain=[('tipe_diklat','=','kompetensi')]
    )