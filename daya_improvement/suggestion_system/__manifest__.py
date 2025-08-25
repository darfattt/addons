# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


{
    'name': 'Suggestion System',
    'version': '1.0',
    'category': 'Employee Improvement',
    'sequence': 81,
    'summary': 'Suggestion System Form Online',
    'description': """
       """,
    # 'website': '',
    'depends': ['report_xlsx','hr'],
    'images': [
        'static/description/icon.png'
    ],
    'data': [
        'views/suggestion_system_custom_css.xml',
        'views/suggestion_system_view.xml',
        'views/suggestion_system_line_view.xml',
        'views/pdf_viewer.xml',
        'security/suggestion_system_group.xml',
        'security/ir.model.access.csv',
        'wizard/wizard.xml',
        'wizard/nilai_ss_wizard.xml',
        'wizard/report_wizard.xml',
    	'data/mail_template.xml',
    ],
    'demo': [
        # 'data/hr_attendance_demo.xml'
        # 'views/suggestion_system_view.xml'
    ],
    'installable': True,
    'auto_install': False,
    'qweb': [
        # "static/src/xml/attendance.xml",
    ],
    'application': True,
}
