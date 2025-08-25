# -*- encoding: utf-8 -*-

{
    'name': 'Web Printscreen & Group Expand',
    'version': '1.0',
    'category': 'Web',
    'description': """
        Module to export current active tree view in to excel report and expand group in list
    """,
    'author': 'Adrianto Tedjokusumo',
    'website': '',
    'depends': ['web'],
    'data': ['views/web_printscreen_and_groupby_expand.xml'],
    'qweb': ['static/src/xml/web_printscreen_and_groupby_expand_template.xml'],
    'installable': True,
    'application': True,
    'auto_install': False,
    'web_preload': False,
}

# vim:expandtab:smartindent:tabstop=4:softtabstop=4:shiftwidth=4: