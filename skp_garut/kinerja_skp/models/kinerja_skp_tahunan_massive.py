# -*- coding: utf-8 -*-
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from odoo import api, fields, models, tools, _


class KinerjaSKPTahunanMassive(models.TransientModel):
    _name = 'kinerja.skp.tahunan.massive'

    @api.multi
    def terima_semua_target(self):
        ctx = self.env.context
        print 'terima target.... '

        kinerja_ids = self.env['kinerja.skp.tahunan'].search( [('id', 'in', ctx['active_ids']),('state', '=', 'evaluated')] )
        print "total process : ",len(kinerja_ids)
        if kinerja_ids:
            for kinerja in kinerja_ids :
                kinerja.set_confirm()
