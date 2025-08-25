# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


{
    'name': 'Report SS Percentage',
    'version': '1.0',
    'category': 'Report SS',
    'sequence': 81,
    'summary': 'Report SS',
    'description': """
       """,
    # 'website': '',
    'depends': ['base','report_xlsx','suggestion_system'],
    'data': [
        'wizard/view_report_ss_percentage.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
}
