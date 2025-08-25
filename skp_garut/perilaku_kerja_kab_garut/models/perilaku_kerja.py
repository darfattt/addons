# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time
from odoo import _, api, fields, models
from odoo.exceptions import ValidationError

class PerilakuKerja(models.Model):
    _inherit = 'perilaku.kerja'

    # update poin  [{'nilai_akhir': 78.4, 'nilai_disiplin': 100.0, 'nilai_kerjasama': 5.0, 'nilai_kepemimpinan': 0, 'nilai_komitmen': 100, 'nilai_pelayanan': 90.0, 'jumlah_perhitungan': 392.0, 'nilai_integritas': 97.0}]

    @api.one
    def prepare_task_poin_calculation(self):
        print "prepare_task_poin_calculation from inherit..."
        pembagi = 5.00
        jumlah_perhitungan = self.nilai_pelayanan + self.nilai_disiplin + self.nilai_kerjasama + self.nilai_komitmen + self.nilai_integritas
        if self.tipe_jabatan == 'struktural':
            pembagi=6.00
            jumlah_perhitungan += self.nilai_kerjasama

        nilai_akhir = float(jumlah_perhitungan) / pembagi

        point = {
            'nilai_akhir' : nilai_akhir,
            'jumlah_perhitungan' : jumlah_perhitungan
        }
        return point

