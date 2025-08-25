# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import datetime

from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class Jabatan(models.Model):
    _name = "jabatan"
    _description = "Jabatan"

    name = fields.Char(
        string='Jabatan',
        size=500,
        required=True,
    )
    kode = fields.Char(
        string='Kode',
        size=12,
        required=False,
    )
    unit_kerja_id = fields.Many2one(
        string='Unit Kerja',
        comodel_name='unit.kerja',
        required=True
    )
    company_id = fields.Many2one(
        string='SKPD',
        comodel_name='res.company',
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
    nama_alias = fields.Char(
        string='Alias Jabatan',
        size=350,
        help='Nama Jabatan Yang Terlampir Dalam Surat Sesuai Dengan Standarisasi Nomenteratur'
    )
    deskripsi = fields.Text(
        string="Deskripsi Pekerjaan"
    )
    kualifikasi = fields.Text(
        string="Kualifikasi Pendidikan"
    )
    indikator_kinerja_jabatan_ids = fields.One2many(
        string='Indikator Kinerja Jabatan',
        comodel_name="indikator.kinerja.jabatan",
        inverse_name="jabatan_id"
    )
    uraian_tugas_jabatan_ids = fields.One2many(
        string='Uraian Tugas',
        comodel_name="uraian.tugas.jabatan",
        inverse_name="jabatan_id"
    )
    kelas_jabatan_id = fields.Many2one(
        string='Kelas Jabatan',
        comodel_name='kelas.jabatan'
    )
    nilai_poin_jabatan = fields.Float('Nilai Poin Jabatan')
    nihj = fields.Float('IHNJ')
    tkd = fields.Float('TKD')

class IndikatorKinerjaJabatan(models.Model):
    _name = "indikator.kinerja.jabatan"
    _description = "Indikator Kinerja Jabatan"

    name = fields.Char(
        string='Indikator Kinerja Jabatan',
        size=512,
        required=True
    )
    jabatan_id = fields.Many2one(
        string='Jabatan',
        comodel_name="jabatan",
    )
    active = fields.Boolean(
        string='Aktif',
        default=True,
    )

class UraianTugasJabatan(models.Model):
    _name = "uraian.tugas.jabatan"
    _description = "Uraian Tugas Jabatan"

    name = fields.Char(
        string='Uraian Tugas',
        size=512,
        required=True
    )
    jabatan_id = fields.Many2one(
        string='Jabatan',
        comodel_name="jabatan",
    )
    active = fields.Boolean(
        string='Aktif',
        default=True,
    )
