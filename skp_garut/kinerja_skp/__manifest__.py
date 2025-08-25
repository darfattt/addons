# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Kinerja SKP',
    'version': '10.0.0.0.1',
    'category': 'PrestasiKinerja',
    'icon': '/kinerja_skp/static/src/img/icon.png',
    'depends': [
        'base','mail','kepegawaian','decimal_precision'
    ],
 'description': """
Kinerja SKP
=====================================================
description kinerja skp
--------------------------------------------------------
* Prestasi Kerja
* Target Tahunan
* Realisasi Bulanan
    """,
    'author': 'Darmawan Fatriananda',
    'website': 'https://-',
    'license': 'LGPL-3',
    'data': [
        'security/kinerja_skp_security.xml',
        'security/ir.model.access.csv',
        'views/res_company.xml',
        'views/kinerja_skp_bulanan.xml',
        'views/kinerja_skp_tahunan.xml',
        'views/res_partner.xml',
        'views/kinerja_skp_tahunan_popup.xml',
        'views/satuan_hitung.xml',
        'views/konfigurasi_skp.xml',
        'views/acuan_penilaian.xml',
        'views/kinerja_skp_bulanan_popup.xml',
        'views/menu_prestasi_kerja.xml'
    ],
    'installable': True,
    'application': True,
}
