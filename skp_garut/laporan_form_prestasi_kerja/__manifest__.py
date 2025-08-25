# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Laporan Form Prestasi Kerja',
    'version': '10.0.0.0.1',
    'category': 'Laporan',
    'depends': [
        'rekapitulasi_skp'
    ],
    'description': """
Laporan Form Prestasi Kerja dan Lampuran Realisasi Kinerja
=====================================================
Description Laporan Form Prestasi Kerja
--------------------------------------------------------
    """,
    'author': 'Darmawan Fatriananda Dan Adrianto Tedjokusumo',
    'website': 'https://-',
    'license': 'LGPL-3',
    'data': [
        "views/laporan_form_prestasi_kerja.xml",
        "report/template_laporan_form_prestasi_kerja.xml",
        "views/laporan_lampiran_realisasi_kinerja.xml",
        "report/template_laporan_lampiran_realisasi_kinerja.xml",
        "views/menu_laporan_form_prestasi_kerja.xml"
    ],
    'installable': True,
    'application': True,
}
