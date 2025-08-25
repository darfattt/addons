# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Data Kepegawaian PNS',
    'icon': '/kepegawaian/static/src/img/icon.png',
    'version': '10.0.0.0.1',
    'category': 'Kepegawaian',
    'depends': [
        'base',
    ],
    'author': 'Darmawan Fatriananda, Adrianto Tedjokusumo',
    'website': 'https://-',
    'license': 'LGPL-3',
    'data': [
        'security/kepegawaian_security.xml',
        'security/ir.model.access.csv',
        'views/konfig_eselon.xml',
        'views/konfig_gelar.xml',
        'views/konfig_golongan.xml',
        'views/konfig_jabatan.xml',
        'views/konfig_jurusan.xml',
        'views/konfig_sekolah.xml',
        'views/konfig_tingkat_pendidikan.xml',
        'views/konfig_tipe_bidang_kompetensi.xml',
        'views/konfig_tipe_diklat.xml',
        'views/konfig_unit_kerja.xml',
        'views/res_partner.xml',
        'views/menu_kepegawaian.xml',
        'views/res_users.xml',
    ],
    'installable': True,
    'application': True,
}
