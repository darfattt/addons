# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

from odoo import api, fields, models, tools, _
from odoo.exceptions import ValidationError

class EmailNotifikasiKonfirmasi(models.TransientModel):
    _name = 'email.notifikasi.konfirmasi'
    _description = 'Popup Konfirmasi Email Terkirim'
    message_info = fields.Text(string='Message')