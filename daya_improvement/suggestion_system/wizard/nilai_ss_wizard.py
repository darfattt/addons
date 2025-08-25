from odoo import models, api,fields
from odoo.osv import osv


class wizard_penilaian_ss(models.TransientModel):
    _name = "wizard.penilaian.ss"

    ss_id = fields.Many2one('suggestion.system', 'Improvement')
    nilai = fields.Selection([
        ('bronze', '1'),
        ('silver', '2'),
        ('gold', '3'),
        ('platinum','4'),
        ('diamond','5')
    ], string='Nilai',required=True)

    level = fields.Selection([
        ('bronze', 'Bronze'),
        ('silver', 'Silver'),
        ('gold', 'Gold'),
        ('platinum','Platinum'),
        ('diamond','Diamond')
    ], string='Level')

    # @api.multi
    def action_yes(self):
        # vals = {}
        # vals['imp_id'] = self.imp_id.id
        # vals['nilai'] = self.nilai
        # vals['level'] = self.nilai
        # print('++++++++++vals+++++++++++ : ',vals)

        self.env['suggestion.system'].search([('id','=',self.ss_id.id)]).with_context(okey=True,nilai=self.nilai).action_nilai_ss()

        # self.write(vals)
        
wizard_penilaian_ss()