# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import api, fields, models, tools, _


class TugasTambahanKreatifitasThnMassive(models.TransientModel):
    _name = 'tugas.tambahan.kreatifitas.thn.massive'

    @api.multi
    def verifikasi_semua_kegiatan(self):
        ctx = self.env.context
        print 'verifikasi kinerja .... '

        kinerja_ids = self.env['tugas.tambahan.kreatifitas.thn'].search(
            [('id', 'in', ctx['active_ids']), ('state', '=', 'evaluated')])
        print "total process : ", len(kinerja_ids)
        if kinerja_ids:
            for kinerja in kinerja_ids:
                kinerja.set_done()
