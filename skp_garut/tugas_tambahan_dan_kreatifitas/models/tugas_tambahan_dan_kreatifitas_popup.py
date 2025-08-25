# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import api, fields, models, tools


class TugasTambahanDanKreatifitasProposeRejected(models.TransientModel):
    _name = 'tugas.tambahan.dan.kreatifitas.propose.rejected'

    catatan = fields.Text(string='Catatan', required=True)

    tugas_tambahan_dan_kreatifitas_id = fields.Many2one(
        string='Tugas Tambahan dan Kreatifitas',
        comodel_name="tugas.tambahan.dan.kreatifitas"
    )
    @api.one
    def propose_rejected(self):
        tugas_tambahan_dan_kreatifitas = self.tugas_tambahan_dan_kreatifitas_id
        tugas_tambahan_dan_kreatifitas.catatan_pejabat_penilai = self.catatan
        tugas_tambahan_dan_kreatifitas.set_propose_rejected()


class TugasTambahanDanKreatifitasEvaluateRejected(models.TransientModel):
    _name = 'tugas.tambahan.dan.kreatifitas.evaluate.rejected'

    catatan = fields.Text(string='Catatan', required=True)

    tugas_tambahan_dan_kreatifitas_id = fields.Many2one(
        string='Tugas Tambahan dan Kreatifitas',
        comodel_name="tugas.tambahan.dan.kreatifitas"
    )
    @api.one
    def evaluate_rejected(self):
        tugas_tambahan_dan_kreatifitas = self.tugas_tambahan_dan_kreatifitas_id
        tugas_tambahan_dan_kreatifitas.catatan_verifikatur = self.catatan
        tugas_tambahan_dan_kreatifitas.set_evaluate_rejected()
