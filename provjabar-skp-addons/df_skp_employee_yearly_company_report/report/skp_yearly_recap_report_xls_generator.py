import time
import xlwt
import cStringIO
from xlwt import Workbook, Formula
from report_engine_xls import report_xls
from skp_yearly_recap_report_parser import skp_yearly_recap_report_parser
from decimal import Decimal


class skp_yearly_recap_report_xls_generator(report_xls):
    def generate_xls_report(self, parser, filters, obj, workbook):
        worksheet = workbook.add_sheet(('Laporan Hasil Prestasi Kerja'))
        worksheet.panes_frozen = True
        worksheet.remove_splits = True
        worksheet.portrait = True  # Landscape
        worksheet.fit_wiresult_datah_to_pages = 1
        worksheet.col(1).wiresult_datah = len("ABCDEFG") * 1024

        # Styles (It's used for writing rows / headers)
        info_style = xlwt.easyxf(
            'font: height 220, name Arial, colour_index black, bold on, italic off; align: wrap on, , vert centre, horiz center;pattern: pattern solid, fore_color white;',
            num_format_str='#,##0.00;(#,##0.00)')
        row_normal_style = xlwt.easyxf("borders: top thin, bottom thin, left thin, right thin;",
                                       num_format_str='#,##0.00;(#,##0.00)')
        row_normal_odd_style = xlwt.easyxf('pattern: pattern solid, fore_color silver_ega;',
                                           num_format_str='#,##0.00;(#,##0.00)')
        top_style = xlwt.easyxf(
            'font: height 200, name Arial, colour_index black, bold on, italic off; align: wrap on, vert centre, horiz center;pattern: pattern solid, fore_color white;',
            num_format_str='#,##0.00;(#,##0.00)')
        header_style = xlwt.easyxf(
            'font: height 200, name Arial, colour_index black, bold on, italic off; align: wrap on, vert centre, horiz center;pattern: pattern solid, fore_color silver_ega;',
            num_format_str='#,##0.00;(#,##0.00)')
        header_w_border_style = xlwt.easyxf(
            'font: height 200, name Arial, colour_index black, bold on, italic off; align: wrap on, vert centre, horiz center;pattern: pattern solid, fore_color silver_ega;borders: top thin, bottom thin, left thin, right thin;',
            num_format_str='#,##0.00;(#,##0.00)')
        sum_style = xlwt.easyxf(
            'font: height 200, name Arial, colour_index black, bold on, italic off; align: wrap on, vert centre;pattern: pattern solid, fore_color white;',
            num_format_str='#,##0.00;(#,##0.00)')
        int_number_style = xlwt.easyxf("borders: top thin, bottom thin, left thin, right thin;",
                                       num_format_str='#,##0;(#,##0)')
        dec_number_style = xlwt.easyxf("borders: top thin, bottom thin, left thin, right thin;",
                                       num_format_str='0.00')
        # Specifying columns, the order doesn't matter
        # lamda d,f,p: is a function who has filter,data,parser as the parameters it is expected to the value of the column
        cols_specs = [
            # Infos
            ('Company', 9, 0, 'text', lambda x, d, p: p.get_title('', filters)),
            ('Title', 9, 0, 'text', lambda x, d, p: 'DAFTAR NOMINATIF PENILAIAN PRESTASI KERJA PEGAWAI NEGERI SIPIL'),
            ('Period', 9, 0, 'text', lambda x, d, p: p.get_period(filters)),
            # Main Headers / Rows
            ('No', 1, 20, 'number', lambda x, d, p: 0, xlwt.Row.set_cell_number, int_number_style),
            ('Nama Pegawai', 1, 150, 'text', lambda x, d, p: d.employee_id and d.employee_id.name),
            ('NIP', 1, 90, 'text', lambda x, d, p: d.employee_id and d.employee_id.nip),
            ('Jabatan', 1, 150, 'text',
             lambda x, d, p: d.employee_id and d.employee_id.job_id and d.employee_id.job_id.name or ''),
            ('Nama OPD', 1, 150, 'text',
             lambda x, d, p: d.employee_id and d.employee_id.company_id and d.employee_id.company_id.name or ''),
            ('Unit Kerja', 1, 150, 'text',
             lambda x, d, p: d.employee_id and d.employee_id.department_id and d.employee_id.department_id.name or ''),
            ('TAHUN', 1, 50, 'text',lambda x, d, p: d.target_period_year or ''), 
            ('NILAI_SKP', 1, 40, 'number', lambda x, d, p: d.nilai_skp_percent, xlwt.Row.set_cell_number, dec_number_style),
            ('Perilaku', 1, 40, 'number', lambda x, d, p: d.nilai_perilaku_percent, xlwt.Row.set_cell_number,
             dec_number_style),
            ('ORIENTASI_PELAYANAN', 1, 40, 'number', lambda x, d, p: d.nilai_pelayanan, xlwt.Row.set_cell_number,
             dec_number_style),
            ('Integritas', 1, 40, 'number', lambda x, d, p: d.nilai_integritas, xlwt.Row.set_cell_number,
             dec_number_style),
            ('KOMITMENT', 1, 40, 'number', lambda x, d, p: d.nilai_komitmen, xlwt.Row.set_cell_number,
             dec_number_style),
            ('DISIPLIN', 1, 40, 'number', lambda x, d, p: d.nilai_disiplin, xlwt.Row.set_cell_number,
             dec_number_style),
            ('KERJASAMA', 1, 40, 'number', lambda x, d, p: d.nilai_kerjasama, xlwt.Row.set_cell_number,
             dec_number_style),
            ('KEPEMIMPINAN', 1, 40, 'number', lambda x, d, p: d.nilai_kepemimpinan, xlwt.Row.set_cell_number,
             dec_number_style),
            ('Tugas Tambahan', 1, 40, 'number', lambda x, d, p: d.fn_nilai_tambahan, xlwt.Row.set_cell_number,
             dec_number_style),
            ('Kreatifitas', 1, 40, 'number', lambda x, d, p: d.fn_nilai_kreatifitas, xlwt.Row.set_cell_number,
             dec_number_style),
            ('Nilai Total', 1, 50, 'number', lambda x, d, p: d.nilai_total, xlwt.Row.set_cell_number, dec_number_style),
            ('Sebutan', 1, 100, 'text', lambda x, d, p: ''),
            ('Ket', 1, 100, 'text', lambda x, d, p: ''),

            # Misc
            ('single_empty_column', 1, 0, 'text', lambda x, d, p: ''),
            ('triple_empty_column', 3, 0, 'text', lambda x, d, p: ''),
            ('quadruple_empty_column', 4, 0, 'text', lambda x, d, p: ''),
            ('seventh_empty_column', 7, 0, 'text', lambda x, d, p: ''),
            ('top_perilaku', 8, 0, 'text', lambda x, d, p: 'Perilaku'),

            #additional
            ##								            
            ('ATASANPEJABATPENILAI_ORANG_ID', 1, 90, 'text', lambda x, d, p: ''),
            ('PEJABATPENILAI_ORANG_ID', 1, 90, 'text', lambda x, d, p: ''),
            ('PNSDINILAI_ORANG_ID', 1, 90, 'text', lambda x, d, p: ''),
            ('ATASAN_PENILAI_JABATAN', 1, 150, 'text', lambda x, d, p: self.getJabatan(self.getAtasanBanding(d.employee_id))),
            ('PENILAI_JABATAN', 1, 150, 'text', lambda x, d, p: self.getJabatan(self.getAtasan(d.employee_id))),
            ('PENILAI_GOLONGAN', 1, 150, 'text', lambda x, d, p: self.getGolongan(self.getAtasan(d.employee_id))),
            ('ATASAN_PENILAI_GOLONGAN', 1, 150, 'text', lambda x, d, p: self.getGolongan(self.getAtasanBanding(d.employee_id))),
            ('PENILAI_TMT_GOLONGAN', 1, 150, 'text', lambda x, d, p: self.getTMTGolongan(self.getAtasan(d.employee_id))),
            ('ATASAN_PENILAI_TMT_GOLONGAN', 1, 150, 'text', lambda x, d, p: self.getTMTGolongan(self.getAtasanBanding(d.employee_id))),
            ('PENILAI_UNOR_NAMA', 1, 150, 'text', lambda x, d, p: self.getUnor(self.getAtasan(d.employee_id))),
            ('ATASAN_PENILAI_UNOR_NAMA', 1, 150, 'text', lambda x, d, p: self.getUnor(self.getAtasanBanding(d.employee_id))),
            ('PENILAI_NAMA', 1, 150, 'text', lambda x, d, p: self.getAtasan(d.employee_id) and self.getAtasan(d.employee_id).name),
            ('ATASAN_PENILAI_NAMA', 1, 150, 'text', lambda x, d, p: self.getAtasanBanding(d.employee_id) and self.getAtasanBanding(d.employee_id).name),
            ('PENILAI_NIP_NRP', 1, 150, 'text', lambda x, d, p: self.getAtasan(d.employee_id) and self.getAtasan(d.employee_id).name),
            ('PENILAI_NIP', 1, 150, 'text', lambda x, d, p: self.getAtasan(d.employee_id) and self.getAtasan(d.employee_id).nip),
            ('ATASAN_PENILAI_NIP_NRP', 1, 150, 'text', lambda x, d, p: self.getAtasanBanding(d.employee_id) and self.getAtasanBanding(d.employee_id).name),
            ('ATASAN_PENILAI_NIP', 1, 150, 'text', lambda x, d, p: self.getAtasanBanding(d.employee_id) and self.getAtasanBanding(d.employee_id).nip),
            ('STATUS_PENILAI', 1, 90, 'text', lambda x, d, p: 'PNS'),
            ('STATUS_ATASAN_PENILAI', 1, 90, 'text', lambda x, d, p: 'PNS'),
            ('JENIS_JABATAN', 1, 90, 'text', lambda x, d, p: self.getJenisJabatan(d.employee_id)),
        ]

        row_spec_value = ['No', 'Nama Pegawai', 'NIP', 'PENILAI_NIP', 'ATASAN_PENILAI_NIP',
                        'ATASANPEJABATPENILAI_ORANG_ID', 'PEJABATPENILAI_ORANG_ID','PNSDINILAI_ORANG_ID', 'TAHUN','NILAI_SKP',
                          'ORIENTASI_PELAYANAN', 'Integritas',
                          'KOMITMENT', 'DISIPLIN', 'KERJASAMA', 'KEPEMIMPINAN',
                          'ATASAN_PENILAI_JABATAN','PENILAI_JABATAN','PENILAI_GOLONGAN','ATASAN_PENILAI_GOLONGAN',
                          'PENILAI_TMT_GOLONGAN','ATASAN_PENILAI_TMT_GOLONGAN',
                          'PENILAI_UNOR_NAMA','ATASAN_PENILAI_UNOR_NAMA',
                          'PENILAI_NIP_NRP', 'ATASAN_PENILAI_NIP_NRP', 
                          'PENILAI_NAMA','ATASAN_PENILAI_NAMA','STATUS_PENILAI','STATUS_ATASAN_PENILAI','JENIS_JABATAN']
        min_row_spec_value = ['No', 'Nama Pegawai', 'NIP', 'SKP', 'Perilaku',
                              'Tugas Tambahan', 'Kreatifitas', 'Nilai Total', 'Ket']
        top_table_header = ['seventh_empty_column', 'top_perilaku', 'single_empty_column']
        # Row templates (Order Matters, this joins the columns that are specified in the second parameter)
        company_template = self.xls_row_template(cols_specs, ['Company'])
        title_template = self.xls_row_template(cols_specs, ['Title'])
        period_template = self.xls_row_template(cols_specs, ['Period'])
        row_template = self.xls_row_template(cols_specs, row_spec_value)
        top_header_template = self.xls_row_template(cols_specs, top_table_header)
        if filters['form']['format_print']:
            row_template = self.xls_row_template(cols_specs, min_row_spec_value)
        empty_row_template = self.xls_row_template(cols_specs, ['single_empty_column'])

        # Write infos
        # xls_write_row(worksheet, filters, data parser, row_number, template, style)

        #self.xls_write_row(worksheet, filters, None, parser, 0, title_template, info_style)
        #self.xls_write_row(worksheet, filters, None, parser, 1, company_template, info_style)
        #self.xls_write_row(worksheet, filters, None, parser, 2, period_template, info_style)

        # Write headers (It uses the first parameter of cols_specs)
        #self.xls_write_row(worksheet, filters, None, parser, 4, top_header_template, header_w_border_style)
        self.xls_write_row_header(worksheet, 0, row_template, header_w_border_style, set_column_size=True)
        style = row_normal_style
        row_count = 1
        idx = 1
        result = parser.get_skp_yearly_recap_report_raw(filters);
        for skp_recap_data in result:
            # Write Rows
            style = row_normal_style
            self.xls_write_row_with_indeks(worksheet, filters, skp_recap_data, parser, row_count, row_template, style,
                                           idx)
            idx += 1
            row_count += 1

            # Write Totals

    # Override from report_engine_xls.py
    def create_source_xls(self, cr, uid, ids, filters, report_xml, context=None):
        if not context: context = {}

        # Avoiding context's values change
        context_clone = context.copy()

        rml_parser = self.parser(cr, uid, self.name2, context=context_clone)
        objects = self.getObjects(cr, uid, ids, context=context_clone)
        rml_parser.set_context(objects, filters, ids, 'xls')
        io = cStringIO.StringIO()
        workbook = xlwt.Workbook(encoding='utf-8')
        self.generate_xls_report(rml_parser, filters, rml_parser.localcontext['objects'], workbook)
        workbook.save(io)
        io.seek(0)
        return (io.read(), 'xls')

    def getAtasan(self, employee_id):
        if employee_id and employee_id.user_id_atasan :
            return employee_id.user_id_atasan
        return False

    def getAtasanBanding(self, employee_id):
        if employee_id and employee_id.user_id_banding :
            return employee_id.user_id_banding
        return False

    def getJabatan(self, employee_id):
        if employee_id and employee_id.job_id :
            return employee_id.job_id.name
        return ''
    def getJenisJabatan(self, employee_id):
        if employee_id :
            if employee_id.job_type == 'struktural' :
                return '1'
            elif employee_id.job_type == 'jft' :
                return '2'
            elif employee_id.job_type == 'jfu':
                return '3'
        return ''
    def getGolongan(self, employee_id):
        if employee_id and employee_id.golongan_id :
            return employee_id.golongan_id.name
        return ''
    def getTMTGolongan(self, employee_id):
        if employee_id and employee_id.golongan_id_history :
            tmt = ''
            #for golongan_hist in employee_id.golongan_id_history :
            #    tmt = golongan_hist.date and  time.strftime('%Y-%m-%d', time.strptime(golongan_hist.date,'%Y-%m-%d'))
            golongan_hist = employee_id.golongan_id_history[0]
            tmt = golongan_hist.date and  time.strftime('%Y-%m-%d', time.strptime(golongan_hist.date,'%Y-%m-%d'))
            return tmt
        return ''
    def getUnor(self, employee_id):
        if employee_id and employee_id.department_id :
            return employee_id.department_id.name
        return ''
# Start the reporting service
skp_yearly_recap_report_xls_generator(
    # name (will be referred from skp_yearly_recap_report.py, must add "report." as prefix)
    'report.skp.yearly.recap.xlsx',
    # model
    'skp.yearly.recap.report',
    # file
    'addons/df_skp_employee_yearly_company_report/report/skp_yearly_recap_report.xlsx',
    # parser
    parser=skp_yearly_recap_report_parser,
    # header
    header=True
)