# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Rekapitulasi SKP',
    'version': '10.0.0.0.1',
    'category': 'PrestasiKinerja',
    'depends': [
        'kinerja_skp','perilaku_kerja','tugas_tambahan_dan_kreatifitas','realisasi_kinerja_skp_tahunan'
    ],
 'description': """
Rekapitulasi Kinerja SKP,tugas tambahan,perilaku kerja
=====================================================
Rekap
--------------------------------------------------------
* Rekapitulasi Bulanan
    """,
    'author': 'Darmawan Fatriananda',
    'website': 'https://-',
    'license': 'LGPL-3',
    'data': [
        'security/ir.model.access.csv',
        'views/rekapitulasi_skp.xml',
        'views/rekapitulasi_skp_tahunan.xml',
        'views/menu_rekapitulasi_skp.xml'
    ],
    'installable': True,
    'application': True,
}
