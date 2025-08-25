# -*- encoding: utf-8 -*-

##############################################################################
#
#    OpenERP, Open Source Management Solution
#    Copyright (C) 2013 Savoir-faire Linux (<http://www.savoirfairelinux.com>).
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see <http://www.gnu.org/licenses/>.
#
##############################################################################

{
    'name' : 'Delivery Order Warkum',
    'version' : '1.0',
    "author" : "darmawan.fatria@gmail.com",
    "website" : "-",
    'license': 'AGPL-3',
    'category' : 'Sales',
    'depends' : ['sale','product','sale_fixed_discount'],
    'description': """
This module:
    * for custom addons warkum.id
""",
    'data' : ['views/warkum_delivery_order_view.xml',
    'views/warkum_delivery_order_wizard_view.xml',
            'security/ir.model.access.csv',
            'views/product_template_view.xml',
            'views/sale_order_view.xml',],
    'auto_install': False,
    'installable': True,
}
