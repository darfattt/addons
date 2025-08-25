# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


{
    'name': 'Report Improvement',
    'version': '1.0',
    'category': 'QCC QCP/Report',
    'sequence': 81,
    'summary': 'Report QCC QCP Summary',
    'description': """
       """,
    # 'website': '',
    'depends': ['hr','report_xlsx', 'dym_improvement','suggestion_system'],
    'data': [
        'wizard/report_improvement_view.xml',
        'wizard/report_improvement_tahunan_view.xml',
	'wizard/report_improvement_2_view.xml',
    ],
    'installable': True,
    'auto_install': False,
    'application': True,
}
