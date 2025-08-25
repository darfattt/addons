# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Perilaku Kerja',
    'version': '10.0.0.0.1',
    'category': 'PrestasiKinerja',
    'depends': [
        'kinerja_skp'
    ],
'description': """
Perilaku Kerja
=====================================================
description Perilaku Kerja
--------------------------------------------------------

    """,
    'author': 'Darmawan Fatriananda Dan Adrianto Tedjokusumo',
    'website': 'https://-',
    'license': 'LGPL-3',
    'data': [
        'security/ir.model.access.csv',
        'views/perilaku_kerja.xml',
        'views/perilaku_kerja_popup.xml',
        'views/konfigurasi_perilaku_kerja.xml',
        'views/menu_perilaku_kerja.xml',
        'views/res_partner.xml'
    ],
    'installable': True,
    'application': True,
}
