# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

from odoo import api, fields, models
from odoo.addons.kinerja_skp.models import kinerja_skp_constant

class TemplateLaporan(models.AbstractModel):
    _name = 'report.laporan_rekapitulasi_skp_bulanan.template_laporan'

    def get_company_name(self, data):
        company_id = data['form']['company_id']
        if company_id:
            company_name = self.env['res.company'].browse(company_id).name
            return company_name.upper()

    def get_rekapitulasi_skp_obj(self, data):
        rekapitulasi_skp_ids = data['form']['rekapitulasi_skp_ids']
        if rekapitulasi_skp_ids:
            return self.env['rekapitulasi.skp'].browse(rekapitulasi_skp_ids)

    def format_month(self, input_month):
        dict_month = dict(kinerja_skp_constant.PERIODE_BULAN)
        try:
            return dict_month[input_month]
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
        report = report_obj._get_report_from_name('laporan_rekapitulasi_skp_bulanan.template_laporan')
        docargs = {
            'get_company_name': self.get_company_name,
            'get_rekapitulasi_skp_obj': self.get_rekapitulasi_skp_obj,
            'format_month': self.format_month,
            'format_integer': self.format_integer,
            'doc_ids': self.ids,
            'doc_model': report.model,
            'docs': self,
            'data': data,
        }
        return self.env['report'].render('laporan_rekapitulasi_skp_bulanan.template_laporan', docargs)
