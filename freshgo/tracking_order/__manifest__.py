# -*- coding: utf-8 -*-
# Part of Odoo. See LICENSE file for full copyright and licensing details.


{
    'name': 'Tracking Order',
    'version': '1.0',
    'category': 'Stock',
    'description': """
Custom Module for tracking order.
==============================================================

""",
    'depends': ['point_of_sale'],
    'data': [
        'security/groups.xml',
        'security/ir.model.access.csv',
        'security/ir_rule.xml',
        'views/tracking_order_view.xml',

    ],

    'installable': True,
}
