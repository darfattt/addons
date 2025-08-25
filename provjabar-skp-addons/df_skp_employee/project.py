# -*- encoding: utf-8 -*-
##############################################################################
#
#    Darmawan Fatriananda
#    BKD Pemprov Jabar
#    Copyright (c) 2014 <http://www.asdarfat.wordpress.com.com>
#
#    This program is free software: you can redistribute it and/or modify
#    it under the terms of the GNU Affero General Public License as
#    published by the Free Software Foundation, either version 3 of the
#    License, or (at your option) any later version.
#
#    This program is distributed in the hope that it will be useful,
#    but WITHOUT ANY WARRANTY; without even the implied warranty of
#    MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#    GNU Affero General Public License for more details.
#
#    You should have received a copy of the GNU Affero General Public License
#    along with this program.  If not, see http://www.gnu.org/licenses/.
#
##############################################################################

from openerp.osv import fields, osv
from datetime import datetime,timedelta
import time
from mx import DateTime
import openerp.addons.decimal_precision as dp

class project(osv.Model):
    _inherit = 'project.project'
    def _get_target_total_kuantitas_output_tahunan(self, cr, uid, ids, name, arg, context=None):
        res = {}
        if not ids:
            return res
        for _target in self.browse(cr, uid, ids, context=context):
            total = 0.0
            count =0.0
            if _target.target_jumlah_kuantitas_output >0 :
                if _target.realisasi_lines:
                    for task_obj in _target.realisasi_lines:
                        if task_obj.state == 'done':
                            total+= task_obj.target_jumlah_kuantitas_output
                            count+=1
                    if count >1 :
                        total = total/count;
            res[_target.id]=total
        return res
    def _get_realisasi_total_kuantitas_output_tahunan(self, cr, uid, ids, name, arg, context=None):
        res = {}
        if not ids:
            return res
        for _target in self.browse(cr, uid, ids, context=context):
            total = 0.0
            count =0.0
            if _target.target_jumlah_kuantitas_output >0 :
                if _target.realisasi_lines:
                    for task_obj in _target.realisasi_lines:
                        if task_obj.state == 'done':
                            total+= task_obj.realisasi_jumlah_kuantitas_output
                            count+=1
                    if count >1 :
                        total = total/count
            res[_target.id]=total
        return res
    
    def _get_target_total_biaya_tahunan(self, cr, uid, ids, name, arg, context=None):
        res = {}
        if not ids:
            return res
        for _target in self.browse(cr, uid, ids, context=context):
            total = 0.0
            count =0.0
            if _target.target_biaya >0 :
                if _target.realisasi_lines:
                    for task_obj in _target.realisasi_lines:
                        if task_obj.state == 'done':
                            total+= task_obj.target_biaya
                            count+=1
                    if count >1 :
                        total = total/count;
            res[_target.id]=total
        return res
    def _get_realisasi_total_biaya_tahunan(self, cr, uid, ids, name, arg, context=None):
        res = {}
        if not ids:
            return res
        for _target in self.browse(cr, uid, ids, context=context):
            total = 0.0
            count =0.0
            if _target.target_biaya >0 :
                if _target.realisasi_lines:
                    for task_obj in _target.realisasi_lines:
                        if task_obj.state == 'done':
                            total+= task_obj.realisasi_biaya
                            count+=1
                    if count >1 :
                        total = total/count
            res[_target.id]=total
        return res
    
    def _get_akumulasi_target_realisasi_tahunan(self, cr, uid, _target, context=None):
        data = {}
        total_target_biaya=total_target_waktu=total_target_kualitas=total_target_jumlah_kuantitas_output=total_target_angka_kredit=0
        total_realisasi_biaya=total_realisasi_waktu=total_realisasi_kualitas=total_realisasi_jumlah_kuantitas_output=total_realisasi_angka_kredit=0
        count_biaya=count_waktu=count_kualitas=count_kuantitas=count_angka_kredit=0
        count_of_aspect=count_all=count=total_nilai_target_skp=total_capaian_target_skp=0
        target_satuan_kuantitas=realisasi_satuan_kuantitas=[]
        cnt_2=cnt_1=0
        #load konfigurasi
        try :
                pengali_waktu_ids = self.pool.get('config.skp').search(cr, uid, [('code', '=', 'x_waktu'), ('active', '=', True), ('type', '=', 'nilai')], context=None)
                pengali_waktu = self.pool.get('config.skp').browse(cr, uid, pengali_waktu_ids)[0].config_value_float
                pengali_biaya_ids = self.pool.get('config.skp').search(cr, uid, [('code', '=', 'x_biaya'), ('active', '=', True), ('type', '=', 'nilai')], context=None)
                pengali_biaya = self.pool.get('config.skp').browse(cr, uid, pengali_biaya_ids)[0].config_value_float
                efektifitas_biaya_ids = self.pool.get('config.skp').search(cr, uid, [('code', '=', 'x_std_b'), ('active', '=', True), ('type', '=', 'nilai')], context=None)
                efektifitas_biaya = self.pool.get('config.skp').browse(cr, uid, efektifitas_biaya_ids)[0].config_value_int or 0
                efektifitas_waktu_ids = self.pool.get('config.skp').search(cr, uid, [('code', '=', 'x_std_w'), ('active', '=', True), ('type', '=', 'nilai')], context=None)
                efektifitas_waktu = self.pool.get('config.skp').browse(cr, uid, efektifitas_waktu_ids)[0].config_value_int or 0
        except :
                raise osv.except_osv(_('Invalid Action, Data Konfigurasi Belum Diisi'),
                                _('Proses Tidak Dapat Dilanjutkan Karena User Konfigurasi Penilaian belum dibuat, Silahkan Hubungi admin'))
        #hitung per target 
        if _target:
            employee_obj = _target.user_id and _target.user_id.partner_id 
            if _target.realisasi_lines:
                for task_obj in _target.realisasi_lines:
                    if task_obj.state and task_obj.state != 'cancelled' :
                        total_target_biaya+= task_obj.target_biaya
                        total_target_waktu+= task_obj.target_waktu
                        total_target_kualitas+= task_obj.target_kualitas
                        total_target_jumlah_kuantitas_output+= task_obj.target_jumlah_kuantitas_output
                        total_target_angka_kredit+= task_obj.target_angka_kredit
                        if task_obj.target_satuan_kuantitas_output and task_obj.target_satuan_kuantitas_output.name not in target_satuan_kuantitas:
                            target_satuan_kuantitas.append(task_obj.target_satuan_kuantitas_output.name)
                            cnt_1+=1
                        count_all+=1
                    if task_obj.state and task_obj.state == 'done':
                        total_realisasi_biaya+= task_obj.realisasi_biaya
                        total_realisasi_waktu+= task_obj.realisasi_waktu
                        total_realisasi_kualitas+= task_obj.realisasi_kualitas
                        total_realisasi_jumlah_kuantitas_output+= task_obj.realisasi_jumlah_kuantitas_output
                        total_realisasi_angka_kredit+= task_obj.realisasi_angka_kredit
                        if task_obj.realisasi_satuan_kuantitas_output and task_obj.realisasi_satuan_kuantitas_output.name not in realisasi_satuan_kuantitas:
                            realisasi_satuan_kuantitas.append(task_obj.realisasi_satuan_kuantitas_output.name)
                            cnt_2+=1
                        count+=1
                        
                        
            
            #calculate
            if total_target_jumlah_kuantitas_output > 0 :
                try:
                    nilai = (float(total_realisasi_jumlah_kuantitas_output )/float(total_target_jumlah_kuantitas_output)) *100
                    
                    if nilai > 100 :
                        nilai = 100
                    total_nilai_target_skp+= nilai 
                except : 
                    total_nilai_target_skp+=0
                count_of_aspect+=1           
            
            if total_target_kualitas > 0 :
                try:
                    nilai = (float(total_realisasi_kualitas )/float(total_target_kualitas)) *100
                    
                    if nilai > 100 :
                        nilai = 100
                    total_nilai_target_skp+= nilai
                except : 
                    total_nilai_target_skp+=0
                count_of_aspect+=1
                
            if total_target_waktu > 0 :
                try:
                    
                    if efektifitas_waktu == 1:
                        c=0.0
                        y = float(total_target_waktu)
                        x = float(total_realisasi_waktu)
                        x_efektifitas = 100 - ((x / y) * 100)
                               
                        #if x_efektifitas == 0.0 :
                        #    c = (x / y) * 100
                        if x_efektifitas <= 24.0 : #x_efektifitas != 0.0 and 
                            c = ((pengali_waktu * y - x) / y) * 100
                        if  x_efektifitas > 24.0 :
                            c = ((pengali_waktu * y - x) / y) * 100
                            c = 76 - (c - 100)
                        nilai = c
                    else :
                        nilai= (float(total_realisasi_waktu) /float(total_target_waktu)) * 100
                        
                    
                    if nilai > 100 :
                        nilai = 100
                    total_nilai_target_skp+= nilai
                except : 
                    total_nilai_target_skp+=0
                    
                count_of_aspect+=1            
            
            if total_target_angka_kredit > 0 and employee_obj.job_type == 'jft':
                try:
                    nilai = (float(total_realisasi_angka_kredit) /float(total_target_angka_kredit)) * 100
                    
                    if nilai > 100 :
                        nilai = 100
                    total_nilai_target_skp+= nilai
                except : 
                    total_nilai_target_skp+=0
            #    count_of_aspect+=1         
            if total_target_biaya > 0 and employee_obj.job_type == 'struktural' :
                try:
                    if efektifitas_biaya == 1:
                        d=0.0
                        x=float(total_realisasi_biaya) 
                        y=float(total_target_biaya)
                        x_efektifitas = 100 - ((x / y) * 100)
                        #if x_efektifitas == 0.0 :
                        #    d = (x / y) * 100
                        if  x_efektifitas <= 24.0 : #x_efektifitas != 0.0 and
                            d = ((pengali_biaya * y - x) / y) * 100
                        if  x_efektifitas > 24.0 : 
                            d = ((pengali_biaya * y - x) / y) * 100
                            d = 76 - (d - 100)
                    else :
                        nilai = (float(total_realisasi_biaya) /float(total_target_biaya)) * 100
                    
                    if nilai > 100 :
                        nilai = 100
                    total_nilai_target_skp+= nilai
                except : 
                    total_nilai_target_skp+=0
                count_of_aspect+=1
            
            #update all    
            if count_of_aspect > 0 :
                try:
                    
                    total_capaian_target_skp=total_nilai_target_skp/count_of_aspect
                    
                except : 
                    total_capaian_target_skp=0
                    
            if total_capaian_target_skp > 100 :
                total_capaian_target_skp=100
            if count_all >0 :
                total_target_kualitas=total_target_kualitas/count_all
            if count>0:
                total_realisasi_kualitas=total_realisasi_kualitas/count
            #Concat satuan kuantitas
            target_satuan_kutantitas_all=realisasi_satuan_kutantitas_all=''
            i=0
            for a in realisasi_satuan_kuantitas:
                realisasi_satuan_kutantitas_all+=a+'/'
            i=0
            for a in target_satuan_kuantitas:
                target_satuan_kutantitas_all+=a+'/'
            
            try:
                realisasi_satuan_kutantitas_all = realisasi_satuan_kutantitas_all[0:len(realisasi_satuan_kutantitas_all)-1]
                target_satuan_kutantitas_all = target_satuan_kutantitas_all[0:len(target_satuan_kutantitas_all)-1]
            except:
                print "trim error"
                
            #Mapping Data
            data['total_target_biaya']=total_target_biaya
            data['total_target_waktu']=total_target_waktu
            data['total_target_kualitas']=total_target_kualitas
            data['total_target_jumlah_kuantitas_output']=total_target_jumlah_kuantitas_output
            data['total_target_angka_kredit']=total_target_angka_kredit
            data['total_realisasi_biaya']=total_realisasi_biaya
            data['total_realisasi_waktu']=total_realisasi_waktu
            data['total_realisasi_kualitas']=total_realisasi_kualitas
            data['total_realisasi_jumlah_kuantitas_output']=total_realisasi_jumlah_kuantitas_output
            data['total_realisasi_angka_kredit']=total_realisasi_angka_kredit
            data['total_nilai_target_skp']=total_nilai_target_skp
            data['total_capaian_target_skp']=total_capaian_target_skp
            
            data['total_target_satuan_kuantitas_output']=target_satuan_kutantitas_all
            data['total_realisasi_satuan_kuantitas_output']=realisasi_satuan_kutantitas_all
            
            data['count_of_done']=count
            data['count_of_aspect']=count_of_aspect
        return data
    _columns = {
        'total_target_jumlah_kuantitas_output'     : fields.float('Total Target Kuantitas Output', readonly=True, ),
        'total_target_satuan_kuantitas_output'     : fields.char('Total Target Satuan Kuantitas Output',size=200, readonly=True, ),
        'total_target_angka_kredit'     : fields.float('Total Target Angka Kredit', readonly=True,  digits_compute=dp.get_precision('angka_kredit')), #
        'total_target_kualitas'     : fields.float('Total Target  Kualitas', readonly=True,  digits_compute=dp.get_precision('no_digit'),), #
        'total_target_waktu'     : fields.float('Total Target Waktu', readonly=True,  digits_compute=dp.get_precision('no_digit'),),
        'total_target_biaya'     : fields.float('Total Target Biaya', readonly=True,),  
        
        'total_realisasi_jumlah_kuantitas_output'     : fields.float('Total Realisasi Kuantitas Output', readonly=True, ),
        'total_realisasi_satuan_kuantitas_output'     : fields.char('Total Realisasi Satuan Kuantitas Output',size=200, readonly=True, ),
        'total_realisasi_angka_kredit'     : fields.float('Total Realisasi Angka Kredit', readonly=True,  digits_compute=dp.get_precision('angka_kredit')), #
        'total_realisasi_kualitas'     : fields.float('Total Realisasi  Kualitas', readonly=True, digits_compute=dp.get_precision('no_digit'), ), # digits_compute=dp.get_precision('no_digit'),
        'total_realisasi_waktu'     : fields.float('Total Realisasi Waktu', readonly=True,  digits_compute=dp.get_precision('no_digit'),),
        'total_realisasi_biaya'     : fields.float('Total Realisasi Biaya', readonly=True,),   
         'count_of_done'     : fields.integer('Jumlah Realisasi Yang Sudah Dinilai', readonly=True,),
        'count_of_aspect'     : fields.integer('Jumlah Aspek Yang Dinilai', readonly=True,),  
         'total_nilai_target_skp'     : fields.float('Jumlah Perhitungan', readonly=True,),     
         'total_capaian_target_skp'     : fields.float('Nilai Capaian SKP', readonly=True,),
         
         
    }
project()