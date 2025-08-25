# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


{
    'name': 'Report SS',
    'version': '1.0',
    'category': 'Report Suggestion System',
    'sequence': 81,
    'summary': 'Report SS',
    'description': """
       """,
    # 'website': '',
    'depends': ['hr','report_xlsx','suggestion_system'],
    'data': [
        'wizard/view_report_suggestion_system_tahunan.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
}
