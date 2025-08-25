# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class RiwayatRekapitulasiSKPTahunan(models.Model):
    _name = "riwayat.rekapitulasi.skp.tahunan"
    _description = "Riwayat Rekapitulasi SKP Tahunan"

    rekapitulasi_skp_tahunan_id = fields.Many2one('rekapitulasi.skp.tahunan', string="Rekap Tahunan", )
    active = fields.Boolean(string='Active', default=True)
    company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI)
    partner_id = fields.Many2one('res.partner', string="Data Pegawai", domain=lambda self: [('is_pegawai', '=', True)],
                                 )
    jabatan_id = fields.Many2one('jabatan', string="Jabatan", )
    tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    unit_kerja_id = fields.Many2one('unit.kerja', 'Unit Kerja', )
    golongan_id = fields.Many2one('golongan', 'Golongan', )
    user_id = fields.Many2one('res.users', 'Pegawai Yang Dinilai', )
    pejabat_penilai_user_id = fields.Many2one('res.users', 'Pejabat Penilai')
    atasan_pejabat_penilai_user_id = fields.Many2one('res.users', 'Atasan Pejabat Penilai')
    verifikatur_user_id = fields.Many2one('res.users', 'Verifikatur')
    pejabat_penilai_company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI)
    pejabat_penilai_jabatan_id = fields.Many2one('jabatan', string="Jabatan", )
    pejabat_penilai_tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan', store=True)
    pejabat_penilai_unit_kerja_id = fields.Many2one('unit.kerja', 'Unit Kerja', )
    pejabat_penilai_golongan_id = fields.Many2one('golongan', 'Golongan', )
    pejabat_penilai_partner_id = fields.Many2one('res.partner', string="Data Pegawai", domain=lambda self: [('is_pegawai', '=', True)],)

    atasan_pejabat_penilai_company_id = fields.Many2one('res.company', kinerja_skp_constant.KATEGORI_INSTANSI)
    atasan_pejabat_penilai_jabatan_id = fields.Many2one('jabatan', string="Jabatan", )
    atasan_pejabat_penilai_tipe_jabatan = fields.Selection(related='partner_id.tipe_jabatan', string='Tipe Jabatan',
                                                    store=True)
    atasan_pejabat_penilai_unit_kerja_id = fields.Many2one('unit.kerja', 'Unit Kerja', )
    atasan_pejabat_penilai_golongan_id = fields.Many2one('golongan', 'Golongan', )
    atasan_pejabat_penilai_partner_id = fields.Many2one('res.partner', string="Data Pegawai",
                                                 domain=lambda self: [('is_pegawai', '=', True)], )

    status_jumlah_kinerja_skp = fields.Char('Status jumlah kegiatan')
    jumlah_kinerja_skp_selesai = fields.Integer('Jumlah Kegiatan Selesai', default=0)
    jumlah_kinerja_skp = fields.Integer('Jumlah Kegiatan', default=0)
    nilai_kinerja_skp = fields.Float('Nilai Capaian SKP', default=0)
    nilai_persentase_kinerja_skp = fields.Float('Nilai Capaian SKP(%)', default=0)
    nilai_persentase_kinerja = fields.Float('Nilai Capaian SKP Dan Tgs Tambahan (%)', default=0)
    nilai_tugas_tambahan = fields.Float('Nilai Tugas Tambahan', default=0)
    nilai_kreatifitas = fields.Float('Nilai Kreatifitas', default=0)
    nilai_total = fields.Float('Nilai Total', default=0)
    jumlah_total_perhitungan_skp = fields.Float('Jumlah Total Perhitungan', default=0)
    nilai_tkd = fields.Float('Nilai TKD')
    keterangan = fields.Text('Keterangan')
    indeks_nilai_skp = fields.Char('Indeks SKP',size=20)
