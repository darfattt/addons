# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

import datetime
import logging
import threading

from odoo import api, fields, models, tools, _
from odoo.exceptions import ValidationError

_logger = logging.getLogger(__name__)

class MailMail(models.Model):
    _inherit = "mail.mail"

    @api.model
    def kirim_antrian_email_penilaian_kinerja(self, ids=None):
        print "kirim_antrian_email_penilaian_kinerja ...."
        if not self.ids:
            filters = ['&',
                       ('state', '=', 'outgoing'),
                       '|',
                       ('scheduled_date', '<', datetime.datetime.now()),
                       ('scheduled_date', '=', False),
                       ('subject','like','[NOTIFIKASI')]
            if 'filters' in self._context:
                filters.extend(self._context['filters'])
            ids = self.search(filters).ids
        res = None
        try:
            # auto-commit except in testing mode
            auto_commit = not getattr(threading.currentThread(), 'testing', False)
            res = self.browse(ids).send(auto_commit=auto_commit)
        except Exception:
            _logger.exception("Failed processing mail queue")
        return res

