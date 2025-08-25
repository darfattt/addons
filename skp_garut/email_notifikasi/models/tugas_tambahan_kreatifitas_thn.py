# -*- coding: utf-8 -*-
# Copyright 2016 LasLabs Inc.
# License LGPL-3.0 or later (http://www.gnu.org/licenses/lgpl.html).

from datetime import date, datetime
import time

from odoo import api, fields, models, tools, _
from odoo.exceptions import ValidationError

class TugasTambahanKreatifitasThn(models.Model):
    _inherit = "tugas.tambahan.kreatifitas.thn"

    @api.multi
    def set_propose(self):
        self.ensure_one()
        super(TugasTambahanKreatifitasThn, self).set_propose()
        print "action_send_email....."
        template_ref = self.env.ref('email_notifikasi.propose_notification_email_template')

        # set the template properties
        template_obj = self.env['mail.template'].browse(template_ref.id)

        if self.env['konfigurasi.skp'].search([('kode', '=', 'SENDER')]) and self.env['konfigurasi.skp'].search(
                [('kode', '=', 'SENDER')]).nilai_string:
            email_from = self.env['konfigurasi.skp'].search([('kode', '=', 'SENDER')]).nilai_string
        else:
            raise ValidationError(_(
                'Tolong Hubungi Admin SKP karena konfigurasi pengiriman email bermasalah. (Email Pengirim Belum Terdaftar)'))


        if self.partner_id and self.partner_id.pejabat_penilai_partner_id and self.partner_id.pejabat_penilai_partner_id.email:
            email_to = self.partner_id.pejabat_penilai_partner_id.email
        else:
            raise ValidationError(_('Tolong Lengkapi Data Email Penjabat Penilai'))

        if self.env['konfigurasi.skp'].search([('kode', '=', 'MAIL_SERVER_ID')]) and self.env['konfigurasi.skp'].search(
                [('kode', '=', 'MAIL_SERVER_ID')]).nilai_integer:
            mail_server_id = self.env['konfigurasi.skp'].search([('kode', '=', 'MAIL_SERVER_ID')]).nilai_integer
        else:
            raise ValidationError(_(
                'Tolong Hubungi Admin SKP karena konfigurasi pengiriman email bermasalah. (Outgoing Mail Server Belum Terdaftar)'))

        if self.env['konfigurasi.skp'].search([('kode', '=', 'EMAIL_SUBJECT')]) and self.env['konfigurasi.skp'].search(
                [('kode', '=', 'EMAIL_SUBJECT')]).nilai_string:
            email_subject = self.env['konfigurasi.skp'].search([('kode', '=', 'EMAIL_SUBJECT')]).nilai_string
        else:
            raise ValidationError(_(
                'Tolong Hubungi Admin SKP karena konfigurasi pengiriman email bermasalah. (Email Subject Belum Terisi)'))

        if self.env['konfigurasi.skp'].search([('kode', '=', 'EMAIL_BODY')]) and self.env['konfigurasi.skp'].search(
                [('kode', '=', 'EMAIL_BODY')]).nilai_string:
            email_body = self.env['konfigurasi.skp'].search([('kode', '=', 'EMAIL_BODY')]).nilai_string
        else:
            raise ValidationError(_(
                'Tolong Hubungi Admin SKP karena konfigurasi pengiriman email bermasalah. (Email Body Belum Terisi)'))

        # body_html = email_body % (self.partner_id.nama_lengkap, self.user_id.company_id.name)
        values = {
            'model_id': self.env.ref('tugas_tambahan_dan_kreatifitas.model_tugas_tambahan_kreatifitas_thn').id,
            'email_from': email_from,
            'email_to': email_to,
            'mail_server_id': mail_server_id,
            'auto_delete': True,
            'subject': email_subject,
            'body_html': email_body,
        }
        template_obj.write(values)
        template_obj.send_mail(self.id)
        message_info = 'Target telah diajukan dan notifikasi email perubahan status Penilaian Pejabat Penilai telah dikirimkan ke %s' % email_to

        return {
            'name': 'Konfirmasi Pengajuan Target dan Pengiriman Notifikasi Email',
            'type': 'ir.actions.act_window',
            'view_type': 'form',
            'view_mode': 'form',
            'res_model': 'email.notifikasi.konfirmasi',
            'target': 'new',
            'context': {
                'default_message_info': message_info,
            }
        }

