# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

{
    'name': 'Email Notifikasi SKP Addons',
    'version': '10.0.0.0.1',
    'category': 'Email',
    'depends': [
        'rekapitulasi_skp', 'mail'
    ],
    'description': """
Email Notifikasi SKP Addons
=====================================================
Description Email Notifikasi SKP Addons
--------------------------------------------------------
    """,
    'author': 'Adrianto Tedjokusumo',
    'website': 'https://-',
    'license': 'LGPL-3',
    'data': [
        "data/konfigurasi_skp.xml",
        "views/email_notifikasi.xml",
        "views/template_email_notifikasi.xml"
    ],
    'installable': True,
    'application': True,
}
