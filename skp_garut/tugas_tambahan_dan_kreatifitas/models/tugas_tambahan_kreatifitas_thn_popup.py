# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import api, fields, models, tools


class TugasTambahanKreatifitasThnProposeRejected(models.TransientModel):
    _name = 'tugas.tambahan.kreatifitas.thn.propose.rejected'

    catatan = fields.Text(string='Catatan', required=True)

    tugas_tambahan_kreatifitas_thn_id = fields.Many2one(
        string='Tugas Tambahan dan Kreatifitas',
        comodel_name="tugas.tambahan.kreatifitas.thn"
    )
    @api.one
    def propose_rejected(self):
        tugas_tambahan_kreatifitas_thn = self.tugas_tambahan_kreatifitas_thn_id
        tugas_tambahan_kreatifitas_thn.catatan_pejabat_penilai = self.catatan
        tugas_tambahan_kreatifitas_thn.set_propose_rejected()


class TugasTambahanKreatifitasThnEvaluateRejected(models.TransientModel):
    _name = 'tugas.tambahan.kreatifitas.thn.evaluate.rejected'

    catatan = fields.Text(string='Catatan', required=True)

    tugas_tambahan_kreatifitas_thn_id = fields.Many2one(
        string='Tugas Tambahan dan Kreatifitas',
        comodel_name="tugas.tambahan.kreatifitas.thn"
    )
    @api.one
    def evaluate_rejected(self):
        tugas_tambahan_kreatifitas_thn = self.tugas_tambahan_kreatifitas_thn_id
        tugas_tambahan_kreatifitas_thn.catatan_verifikatur = self.catatan
        tugas_tambahan_kreatifitas_thn.set_evaluate_rejected()
