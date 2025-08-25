# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

from odoo import api, fields, models

class TemplateLaporanForm(models.AbstractModel):
    _name = 'report.laporan_form_prestasi_kerja.template_laporan_form'

    def get_partner_obj(self, data):
        print data
        user_id = data['form']['user_id']
        # print self.env['res.users'].browse(user_id).partner_id
        return self.env['res.users'].browse(user_id).partner_id

    def get_rekapitulasi_skp_obj(self, data):
        rekapitulasi_skp_tahunan_id = data['form']['rekapitulasi_skp_tahunan_id']
        print self.env['rekapitulasi.skp.tahunan'].browse(rekapitulasi_skp_tahunan_id)
        return self.env['rekapitulasi.skp.tahunan'].browse(rekapitulasi_skp_tahunan_id)

    def format_date(self, input_date):
        try:
            val_date = datetime.strptime(input_date, '%Y-%m-%d')
            if val_date.strftime('%B') != 'Pebruari':
                fmt_val = val_date.strftime('%d %B %Y')
            else:
                fmt_val = val_date.strftime('%d') + ' ' + 'Februari' + val_date.strftime('%Y')
            return fmt_val
        except:
            return None

    def format_integer(self, val):
        try:
            return int(val)
        except:
            return None

    @api.model
    def render_html(self, docids, data=None):
        report_obj = self.env['report']
        report = report_obj._get_report_from_name('laporan_form_prestasi_kerja.template_laporan_form')
        docargs = {
            'get_partner_obj': self.get_partner_obj,
            'get_rekapitulasi_skp_obj': self.get_rekapitulasi_skp_obj,
            'format_date': self.format_date,
            'format_integer': self.format_integer,
            'doc_ids': self.ids,
            'doc_model': report.model,
            'docs': self,
            'data': data,
        }
        return self.env['report'].render('laporan_form_prestasi_kerja.template_laporan_form', docargs)
