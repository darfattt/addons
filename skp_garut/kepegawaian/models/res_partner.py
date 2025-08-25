# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class ResPartner(models.Model):
    _inherit = 'res.partner'

    is_pegawai = fields.Boolean(
        string='Pegawai',
        default=True,
    )
    nip = fields.Char(
        string='NIP',
        size=20,
    )
    nama_lengkap = fields.Char(
        string='Nama Lengkap Beserta Gelar',
        compute='_get_nama_lengkap',
        readonly=True,
    )
    tempat_lahir = fields.Char(
        string='Tempat Lahir',
        size=128,
    )
    tanggal_lahir = fields.Date(
        string='Tanggal Lahir',
    )
    agama = fields.Selection([
        ('islam', 'Islam'),
        ('katolik', 'Katolik'),
        ('protestan', 'Protestan'),
        ('hindu', 'Hindu'),
        ('budha', 'Budha')
    ])
    unit_kerja_id = fields.Many2one(
        string='Unit Kerja',
        comodel_name="unit.kerja",
        readonly=True,
        store=True
    )
    jabatan_id = fields.Many2one(
        string='Jabatan',
        comodel_name="jabatan",
        readonly=True,
        store=True
    )
    eselon_id = fields.Many2one(
        string='Eselon',
        comodel_name="eselon",
        readonly=True,
        store=True
    )
    # old job_type
    tipe_jabatan = fields.Selection(
        [
            ('struktural', 'Struktural'),
            ('jft', 'Jabatan Fungsional'),
            ('jfu', 'Pelaksana')
        ],
        string='Jenis Jabatan',
        readonly=True,
        store=True,
    )
    #old user_id_atasan
    pejabat_penilai_partner_id = fields.Many2one(
        string="Pejabat Penilai",
        comodel_name="res.partner",
        domain=lambda self: [
            ('is_pegawai', '=',True)
        ]
    )
    pejabat_penilai_nip = fields.Char(
        string="NIP Pejabat Penilai",
        related='pejabat_penilai_partner_id.nip',
        readonly=True,
    )
    pejabat_penilai_jabatan_id = fields.Many2one(
        string="Jabatan Pejabat Penilai",
        related='pejabat_penilai_partner_id.jabatan_id',
        readonly=True
    )
    # old user_id_banding
    atasan_pejabat_penilai_partner_id = fields.Many2one(
        string="Atasan Pejabat Penilai",
        comodel_name="res.partner",
        domain=lambda self: [
            ('is_pegawai', '=', True)
        ]
    )
    atasan_pejabat_penilai_nip = fields.Char(
        string="NIP Atasan Pejabat Penilai",
        related='atasan_pejabat_penilai_partner_id.nip',
        readonly=True,
    )
    atasan_pejabat_penilai_jabatan_id = fields.Many2one(
        string="Jabatan Atasan Pejabat Penilai",
        related='atasan_pejabat_penilai_partner_id.jabatan_id',
        readonly=True
    )
    gelar_depan_id = fields.Many2one(
        string="Gelar Depan",
        comodel_name="gelar",
        domain=[('tipe_gelar', '=', 'gelar_depan')]
    )
    gelar_belakang_id = fields.Many2one(
        string="Gelar Belakang",
        comodel_name="gelar",
        domain=[('tipe_gelar', '=', 'gelar_belakang')]
    )
    tmt_cpns = fields.Date(
        string='TMT CPNS',
    )
    tmt_pns = fields.Date(
        string='TMT PNS',
    )
    tmt_golongan_akhir = fields.Date(
        string='TMT Gol.Akhir',
    )
    nip_lama = fields.Char(
        string='NIP Lama',
        size=20,
    )
    is_walikota = fields.Boolean(
        string='Walikota',
        default=False
    )
    is_dibagikan = fields.Boolean(
        string='Dibagikan'
    )
    is_persiapan_data = fields.Boolean(
        string='Persiapan Data',
        default=False
    )
    status_data_atasan_pegawai = fields.Boolean(
        string='Kelengkapan Data Atasan',
        compute='_get_status_atasan_data_pegawai',
        readonly=True,
        store=False
    )
    jenis_kelamin = fields.Selection(
        [
            ('L', 'Laki-Laki'),
            ('P', 'Perempuan'),
        ],
        string='Jenis Kelamin'
    )
    is_kepala_instansi = fields.Boolean(
        string='Kepala SKPD',
        readonly=True
    )
    golongan_id = fields.Many2one(
        string='Pangkat/Golongan',
        comodel_name="golongan",
        readonly=True,
        store=True
    )
    partner_riwayat_golongan_ids = fields.One2many(
        string='Riwayat Kepangkatan',
        comodel_name="riwayat.golongan",
        inverse_name="partner_id"
    )
    tingkat_pendidikan_id = fields.Many2one(
        string='Tingkat Pendidikan',
        comodel_name="tingkat.pendidikan",
        readonly=True,
        store=True
    )
    sekolah_id = fields.Many2one(
        string='Sekolah',
        comodel_name="sekolah",
        readonly=True,
        store=True
    )
    jurusan_id = fields.Many2one(
        string='Jurusan Pendidikan',
        comodel_name="jurusan",
        readonly=True,
        store=True
    )
    tahun_lulus = fields.Integer(
        string='Tahun Lulus',
        size=4,
        readonly=True,
        store=True
    )
    partner_riwayat_pendidikan_ids = fields.One2many(
        string='Riwayat Pendidikan',
        comodel_name="riwayat.pendidikan",
        inverse_name="partner_id"
    )
    masa_kerja = fields.Integer(
        string='Masa Kerja',
        compute='_get_masa_kerja',
        readonly=True,
        store=False
    )
    tahun_pengangkatan_pns = fields.Char(
        string='Tahun Pengangkatan PNS',
        readonly=True,
        store=True
    )
    sk_pengangkatan_pns = fields.Char(
        string='NO SK Pengangkatan PNS',
        readonly=True,
        store=True
    )
    tahun_terakhir_golongan = fields.Char(
        string='Tahun SK Pangkat Terakhir',
        readonly=True,
        store=True
    )
    status_hukuman_disiplin = fields.Boolean(
        string='Status Tidak Ada Hukuman Disiplin',
        readonly=True,
        store=True,
        default=True
    )
    partner_riwayat_hukuman_ids = fields.One2many(
        string='Riwayat Hukuman Disiplin',
        comodel_name="riwayat.hukuman.disiplin",
        inverse_name="partner_id"
    )
    partner_riwayat_jabatan_ids = fields.One2many(
        string='Riwayat Jabatan',
        comodel_name="riwayat.jabatan",
        inverse_name="partner_id"
    )
    usia = fields.Integer(
        string='Usia',
        compute='_get_usia',
        readonly=True,
        store=False
    )
    # diklat
    partner_riwayat_kepemimpinan_ids = fields.One2many(
        string='Riwayat Diklat Kepemimpinan',
        comodel_name="riwayat.diklat.kepemimpinan",
        inverse_name="partner_id"
    )
    partner_riwayat_fungsional_ids = fields.One2many(
        string='Riwayat Diklat Fungsional',
        comodel_name="riwayat.diklat.fungsional",
        inverse_name="partner_id"
    )
    partner_riwayat_teknik_ids = fields.One2many(
        string='Riwayat Diklat Teknik',
        comodel_name="riwayat.diklat.teknik",
        inverse_name="partner_id"
    )
    partner_riwayat_penataran_ids = fields.One2many(
        string='Riwayat Penataran',
        comodel_name="riwayat.penataran",
        inverse_name="partner_id"
    )
    partner_riwayat_kompetensi_ids = fields.One2many(
        string='Riwayat Bidang Kompetensi',
        comodel_name="riwayat.bidang.kompetensi",
        inverse_name="partner_id"
    )
    
    _sql_constraints = [
        ('nip_uniq',
         'unique (nip)',
         'Data Tidak Bisa Dimasukan, NIP Sudah Tersedia')
    ]

    # action from menu data pribadi
    def menu_data_pribadi(self):
        form_view_id = self.env['ir.model.data'].get_object_reference('kepegawaian', 'data_pribadi_form_view')[1]
        res = {
            "name": "Data Pegawai",
            "type": "ir.actions.act_window",
            "res_model": "res.partner",
            "view_mode": "form",
            "views": [[form_view_id, "form"]],
            "res_id": self.env.user.partner_id.id,
        }
        return res

    @api.onchange('pejabat_penilai_partner_id')
    def onchange_pejabat_penilai(self):
        self.pejabat_penilai_nip = self.pejabat_penilai_partner_id.nip or False
        self.pejabat_penilai_jabatan_id = self.pejabat_penilai_partner_id.jabatan_id or False

    @api.onchange('atasan_pejabat_penilai_partner_id')
    def onchange_atasan_pejabat_penilai(self):
        self.atasan_pejabat_penilai_nip = self.atasan_pejabat_penilai_partner_id.nip or False
        self.atasan_pejabat_penilai_jabatan_id = self.atasan_pejabat_penilai_partner_id.jabatan_id or False

    @api.multi
    @api.depends('gelar_depan_id', 'gelar_belakang_id')
    def _get_nama_lengkap(self):
        for employee in self:
            fullname = employee.name
            if employee.gelar_depan_id and employee.gelar_depan_id.name:
                fullname = employee.gelar_depan_id.name + ' ' + fullname
            if employee.gelar_belakang_id and employee.gelar_belakang_id.name:
                fullname = fullname + ' ' + employee.gelar_belakang_id.name
            employee.nama_lengkap = fullname

    @api.multi
    @api.depends('pejabat_penilai_partner_id', 'atasan_pejabat_penilai_partner_id', 'company_id')
    def _get_status_atasan_data_pegawai(self):
        for employee in self:
            if not employee.pejabat_penilai_partner_id or not employee.atasan_pejabat_penilai_partner_id or not employee.company_id:
                employee.status_data_atasan_pegawai = False
            else:
                employee.status_data_atasan_pegawai = True

    @api.multi
    @api.depends('tanggal_lahir')
    def _get_usia(self):
        for employee in self:
            if employee.tanggal_lahir:
                tahun_lahir = time.strftime('%Y', time.strptime(employee.tanggal_lahir,'%Y-%m-%d'))
                employee.usia = date.today().year - int(tahun_lahir)

    @api.multi
    @api.depends('tahun_pengangkatan_pns')
    def _get_masa_kerja(self):
        for employee in self:
            if employee.tahun_pengangkatan_pns:
                employee.masa_kerja = date.today().year - int(employee.tahun_pengangkatan_pns)

    @api.model
    def create(self, vals):
        if vals.get('partner_riwayat_jabatan_ids'):
            dict = {}
            for riwayat in vals.get('partner_riwayat_jabatan_ids'):
                if dict and riwayat[2].get('tanggal') > dict['tanggal'] or len(dict) == 0 :
                    dict['tanggal'] = riwayat[2].get('tanggal')
                    dict['unit_kerja_id'] = riwayat[2].get('unit_kerja_id')
                    dict['eselon_id'] = riwayat[2].get('eselon_id')
                    dict['jabatan_id'] = riwayat[2].get('jabatan_id')
                    dict['tipe_jabatan'] = riwayat[2].get('tipe_jabatan') if riwayat[2].get('tipe_jabatan') else ''
            if dict:
                vals['unit_kerja_id'] = dict['unit_kerja_id']
                vals['eselon_id'] = dict['eselon_id']
                vals['jabatan_id'] = dict['jabatan_id']
                if dict['tipe_jabatan']:
                    vals['tipe_jabatan'] = dict['tipe_jabatan']

        if vals.get('partner_riwayat_golongan_ids'):
            dict_gol_desc = {}
            dict_gol_asc = {}
            for riwayat in vals.get('partner_riwayat_golongan_ids'):
                if dict_gol_desc and riwayat[2].get('tanggal') > dict_gol_desc['tanggal'] or len(dict_gol_desc) == 0:
                    dict_gol_desc['tanggal'] = riwayat[2].get('tanggal')
                    dict_gol_desc['golongan_id'] = riwayat[2].get('golongan_id')
                if riwayat[2].get('jenis_sk') == 'pns' and (dict_gol_asc and riwayat[2].get('tanggal') < dict_gol_asc['tanggal'] or len(dict_gol_asc) == 0):
                    dict_gol_asc['tanggal'] = riwayat[2].get('tanggal')
                    dict_gol_asc['name'] = riwayat[2].get('name')
            if dict_gol_desc:
                vals['golongan_id'] = dict_gol_desc['golongan_id']
                vals['tahun_terakhir_golongan'] = time.strftime('%Y', time.strptime(dict_gol_desc['tanggal'], '%Y-%m-%d'))
            if dict_gol_asc:
                vals['sk_pengangkatan_pns'] = dict_gol_asc['name']
                vals['tahun_pengangkatan_pns'] = time.strftime('%Y', time.strptime(dict_gol_asc['tanggal'], '%Y-%m-%d'))
                # vals['masa_kerja'] = date.today().year - int(vals['tahun_pengangkatan_pns'])

        if vals.get('partner_riwayat_hukuman_ids'):
            vals['status_hukuman_disiplin'] = True
            for riwayat in vals.get('partner_riwayat_hukuman_ids'):
                if riwayat[2].get('tanggal') <= date.today() <= riwayat[2].get('tanggal_akhir'):
                    vals['status_hukuman_disiplin'] = False

        # if vals.get('partner_riwayat_pendidikan_ids'):
        #     dict = {}
        #     for riwayat in vals.get('partner_riwayat_pendidikan_ids'):
        #         if dict and int(riwayat[2].get('tahun_lulus')) > int(dict['tahun_lulus']) or len(dict) == 0:
        #             dict['tahun_lulus'] = riwayat[2].get('tahun_lulus')
        #             dict['tingkat_pendidikan_id'] = riwayat[2].get('tingkat_pendidikan_id')
        #             dict['sekolah_id'] = riwayat[2].get('sekolah_id')
        #             dict['jurusan_id'] = riwayat[2].get('jurusan_id') #if riwayat[2].get('jurusan_id') else False
        #     if dict:
        #         vals['tahun_lulus'] = dict['tahun_lulus']
        #         vals['tingkat_pendidikan_id'] = dict['tingkat_pendidikan_id']
        #         vals['sekolah_id'] = dict['sekolah_id']
        #         if dict['jurusan_id']:
        #             vals['jurusan_id'] = dict['jurusan_id']

        res = super(ResPartner, self).create(vals)
        return res

    @api.multi
    def write(self, vals):
        if vals.get('partner_riwayat_jabatan_ids'):
            dict = {}
            is_not_empty = False
            count_delete = 0
            for riwayat in vals.get('partner_riwayat_jabatan_ids'):
                # create
                if riwayat[0] == 0:
                    is_not_empty = True
                    if dict and riwayat[2].get('tanggal') > dict['tanggal'] or len(dict) == 0:
                        dict['tanggal'] = riwayat[2].get('tanggal')
                        dict['unit_kerja_id'] = riwayat[2].get('unit_kerja_id')
                        dict['eselon_id'] = riwayat[2].get('eselon_id')
                        dict['jabatan_id'] = riwayat[2].get('jabatan_id')
                        dict['tipe_jabatan'] = riwayat[2].get('tipe_jabatan') if riwayat[2].get('tipe_jabatan') else ''
                # edit
                elif riwayat[0] == 1:
                    is_not_empty = True
                    old_data = self.env['riwayat.jabatan'].browse(riwayat[1])
                    if dict and riwayat[2].get('tanggal') and riwayat[2].get('tanggal') > dict['tanggal'] or dict and old_data.tanggal > dict['tanggal'] or len(dict) == 0:
                        dict['tanggal'] = riwayat[2].get('tanggal') if riwayat[2].get('tanggal') else old_data.tanggal
                        dict['unit_kerja_id'] = riwayat[2].get('unit_kerja_id') if riwayat[2].get('unit_kerja_id') else old_data.unit_kerja_id.id
                        dict['eselon_id'] = riwayat[2].get('eselon_id') if riwayat[2].get('eselon_id') else old_data.eselon_id.id
                        dict['jabatan_id'] = riwayat[2].get('jabatan_id') if riwayat[2].get('jabatan_id') else old_data.jabatan_id.id
                        dict['tipe_jabatan'] = riwayat[2].get('tipe_jabatan') if riwayat[2].get('tipe_jabatan') else old_data.tipe_jabatan
                # delete
                elif riwayat[0] == 2:
                    count_delete+=1
                # do nothing
                elif riwayat[0] == 4:
                    old_data = self.env['riwayat.jabatan'].browse(riwayat[1])
                    if dict and old_data.tanggal > dict['tanggal'] or len(dict) == 0:
                        dict['tanggal'] = old_data.tanggal
                        dict['unit_kerja_id'] = old_data.unit_kerja_id.id
                        dict['eselon_id'] = old_data.eselon_id.id
                        dict['jabatan_id'] = old_data.jabatan_id.id
                        dict['tipe_jabatan'] = old_data.tipe_jabatan
            if dict:
                vals['unit_kerja_id'] = dict['unit_kerja_id']
                vals['eselon_id'] = dict['eselon_id']
                vals['jabatan_id'] = dict['jabatan_id']
                if dict['tipe_jabatan']:
                    vals['tipe_jabatan'] = dict['tipe_jabatan']
            if not is_not_empty and count_delete > 0 and count_delete == len(self.partner_riwayat_jabatan_ids):
                vals['unit_kerja_id'] = False
                vals['eselon_id'] = False
                vals['jabatan_id'] = False
                vals['tipe_jabatan'] = ''

        if vals.get('partner_riwayat_golongan_ids'):
            dict_gol_desc = {}
            dict_gol_asc = {}
            is_not_empty = False
            count_delete = 0
            for riwayat in vals.get('partner_riwayat_golongan_ids'):
                # create
                if riwayat[0] == 0:
                    is_not_empty = True
                    if dict_gol_desc and riwayat[2].get('tanggal') > dict_gol_desc['tanggal'] or len(dict_gol_desc) == 0:
                        dict_gol_desc['tanggal'] = riwayat[2].get('tanggal')
                        dict_gol_desc['golongan_id'] = riwayat[2].get('golongan_id')
                    if riwayat[2].get('jenis_sk') == 'pns' and (dict_gol_asc and riwayat[2].get('tanggal') < dict_gol_asc['tanggal'] or len(dict_gol_asc) == 0):
                        dict_gol_asc['tanggal'] = riwayat[2].get('tanggal')
                        dict_gol_asc['name'] = riwayat[2].get('name')
                # edit
                elif riwayat[0] == 1:
                    is_not_empty = True
                    old_data = self.env['riwayat.golongan'].browse(riwayat[1])
                    if dict_gol_desc and riwayat[2].get('tanggal') and riwayat[2].get('tanggal') > dict_gol_desc['tanggal'] or dict_gol_desc and old_data.tanggal > dict_gol_desc['tanggal'] or len(dict_gol_desc) == 0:
                        dict_gol_desc['tanggal'] = riwayat[2].get('tanggal') if riwayat[2].get('tanggal') else old_data.tanggal
                        dict_gol_desc['golongan_id'] = riwayat[2].get('golongan_id') if riwayat[2].get('golongan_id') else old_data.golongan_id.id
                    if riwayat[2].get('jenis_sk') and riwayat[2].get('jenis_sk') == 'pns' or old_data.jenis_sk == 'pns':
                        if dict_gol_asc and riwayat[2].get('tanggal') and riwayat[2].get('tanggal') < dict_gol_asc['tanggal'] or dict_gol_asc and old_data.tanggal < dict_gol_asc['tanggal'] or len(dict_gol_asc) == 0:
                            dict_gol_asc['tanggal'] = riwayat[2].get('tanggal') if riwayat[2].get('tanggal') else old_data.tanggal
                            dict_gol_asc['name'] = riwayat[2].get('name') if riwayat[2].get('name') else old_data.name
                # delete
                elif riwayat[0] == 2:
                    count_delete += 1
                # do nothing
                elif riwayat[0] == 4:
                    old_data = self.env['riwayat.golongan'].browse(riwayat[1])
                    if dict_gol_desc and old_data.tanggal > dict_gol_desc['tanggal'] or len(dict_gol_desc) == 0:
                        dict_gol_desc['tanggal'] = old_data.tanggal
                        dict_gol_desc['golongan_id'] = old_data.golongan_id.id
                    if old_data.jenis_sk == 'pns' and (dict_gol_asc and old_data.tanggal < dict_gol_asc['tanggal'] or len(dict_gol_asc) == 0):
                        dict_gol_asc['tanggal'] = old_data.tanggal
                        dict_gol_asc['name'] = old_data.name
            if dict_gol_desc:
                vals['golongan_id'] = dict_gol_desc['golongan_id']
                vals['tahun_terakhir_golongan'] = time.strftime('%Y', time.strptime(dict_gol_desc['tanggal'],'%Y-%m-%d'))
            if dict_gol_asc:
                vals['sk_pengangkatan_pns'] = dict_gol_asc['name']
                vals['tahun_pengangkatan_pns'] = time.strftime('%Y', time.strptime(dict_gol_asc['tanggal'],'%Y-%m-%d'))
                # vals['masa_kerja'] = date.today().year - int(vals['tahun_pengangkatan_pns'])
            if not is_not_empty and count_delete > 0 and count_delete == len(self.partner_riwayat_golongan_ids):
                vals['golongan_id'] = False
                vals['tahun_terakhir_golongan'] = ''
                vals['sk_pengangkatan_pns'] = ''
                vals['tahun_pengangkatan_pns'] = ''
                # vals['masa_kerja'] = 0

        if vals.get('partner_riwayat_hukuman_ids'):
            vals['status_hukuman_disiplin'] = True
            for riwayat in vals.get('partner_riwayat_hukuman_ids'):
                # create
                if riwayat[0] == 0:
                    print date.today()
                    print riwayat[2].get('tanggal')
                    print riwayat[2].get('tanggal_akhir')
                    if riwayat[2].get('tanggal') <= str(date.today()) <= riwayat[2].get('tanggal_akhir'):
                        vals['status_hukuman_disiplin'] = False
                # edit
                elif riwayat[0] == 1:
                    old_data = self.env['riwayat.hukuman.disiplin'].browse(riwayat[1])
                    start_date = riwayat[2].get('tanggal') if riwayat[2].get('tanggal') else old_data.tanggal
                    end_date = riwayat[2].get('tanggal_akhir') if riwayat[2].get('tanggal_akhir') else old_data.tanggal_akhir
                    if start_date <= str(date.today()) <= end_date:
                        vals['status_hukuman_disiplin'] = False
                # do nothing
                elif riwayat[0] == 4:
                    old_data = self.env['riwayat.hukuman.disiplin'].browse(riwayat[1])
                    if old_data.tanggal <= str(date.today()) <= old_data.tanggal_akhir:
                        vals['status_hukuman_disiplin'] = False

        # if vals.get('partner_riwayat_pendidikan_ids'):
        #     print vals.get('partner_riwayat_pendidikan_ids')
        #     dict = {}
        #     is_not_empty = False
        #     count_delete = 0
        #     for riwayat in vals.get('partner_riwayat_pendidikan_ids'):
        #         # create
        #         if riwayat[0] == 0:
        #             is_not_empty = True
        #             if dict and int(riwayat[2].get('tahun_lulus')) > int(dict['tahun_lulus']) or len(dict) == 0:
        #                 dict['tahun_lulus'] = riwayat[2].get('tahun_lulus')
        #                 dict['tingkat_pendidikan_id'] = riwayat[2].get('tingkat_pendidikan_id')
        #                 dict['sekolah_id'] = riwayat[2].get('sekolah_id')
        #                 dict['jurusan_id'] = riwayat[2].get('jurusan_id') #if riwayat[2].get('jurusan_id') else False
        #         # edit
        #         elif riwayat[0] == 1:
        #             is_not_empty = True
        #             old_data = self.env['riwayat.pendidikan'].browse(riwayat[1])
        #             if dict and riwayat[2].get('tahun_lulus') and int(riwayat[2].get('tahun_lulus')) > int(dict['tahun_lulus']) or dict and int(old_data.tahun_lulus) > int(dict['tahun_lulus']) or len(dict) == 0:
        #                 dict['tahun_lulus'] = riwayat[2].get('tahun_lulus') if riwayat[2].get('tahun_lulus') else old_data.tahun_lulus
        #                 dict['tingkat_pendidikan_id'] = riwayat[2].get('tingkat_pendidikan_id') if riwayat[2].get('tingkat_pendidikan_id') else old_data.tingkat_pendidikan_id.id
        #                 dict['sekolah_id'] = riwayat[2].get('sekolah_id') if riwayat[2].get('sekolah_id') else old_data.sekolah_id.id
        #                 dict['jurusan_id'] = riwayat[2].get('jurusan_id') or old_data.jurusan_id and old_data.jurusan_id.id#if riwayat[2].get('jurusan_id') else old_data.jurusan_id and old_data.jurusan_id.id or False
        #         # delete
        #         elif riwayat[0] == 2:
        #             count_delete += 1
        #         # do nothing
        #         elif riwayat[0] == 4:
        #             old_data = self.env['riwayat.pendidikan'].browse(riwayat[1])
        #             if dict and int(old_data.tahun_lulus) > int(dict['tahun_lulus']) or len(dict) == 0:
        #                 print "not edit content = ", riwayat[1]
        #                 dict['tahun_lulus'] = old_data.tahun_lulus
        #                 dict['tingkat_pendidikan_id'] = old_data.tingkat_pendidikan_id.id
        #                 dict['sekolah_id'] = old_data.sekolah_id.id
        #                 dict['jurusan_id'] = old_data.jurusan_id and old_data.jurusan_id.id #or False
        #     if dict:
        #         vals['tahun_lulus'] = dict['tahun_lulus']
        #         vals['tingkat_pendidikan_id'] = dict['tingkat_pendidikan_id']
        #         vals['sekolah_id'] = dict['sekolah_id']
        #         if dict['jurusan_id']:
        #             vals['jurusan_id'] = dict['jurusan_id']
        #     if not is_not_empty and count_delete > 0 and count_delete == len(self.partner_riwayat_pendidikan_ids):
        #         vals['tahun_lulus'] = 0
        #         vals['tingkat_pendidikan_id'] = False
        #         vals['sekolah_id'] = False
        #         vals['jurusan_id'] = False
        # print vals
        res = super(ResPartner, self).write(vals)
        return res