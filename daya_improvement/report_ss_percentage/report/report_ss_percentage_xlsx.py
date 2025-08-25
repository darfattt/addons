from odoo import models, exceptions, _
import time
import logging
from odoo.exceptions import MissingError, UserError, ValidationError


class report_ss_percentage_xlsx(models.AbstractModel):
    _name = 'report.suggestion_system.report_ss_percentage'
    _inherit = 'report.report_xlsx.abstract'

    def get_data(self, tahun, department_ids):
        _logger = logging.getLogger(__name__)

        where_department = " 1=1 "
        if department_ids:
            where_department = " d.id in %s " % str(tuple(department_ids)).replace(',)', ')')


        report_ss = {
            'type': 'Track',
            'title': '',
            'title_short': ''}

        query = """
            with z as (
                select 
                    e.id,
                    e.name as employee_name,
                    e.department_id,
                    d.name,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-01-31' or imp.create_date::date between '"""+str(tahun)+"""-02-01' and '"""+str(tahun)+"""-02-28' then 1 else 0 end) as jan_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-02-01' and '"""+str(tahun)+"""-02-28' or imp.create_date::date between '"""+str(tahun)+"""-02-01' and '"""+str(tahun)+"""-02-28' then 1 else 0 end) as feb_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-03-01' and '"""+str(tahun)+"""-03-31' or imp.create_date::date between '"""+str(tahun)+"""-03-01' and '"""+str(tahun)+"""-03-31' then 1 else 0 end) as mar_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-04-01' and '"""+str(tahun)+"""-04-30' or imp.create_date::date between '"""+str(tahun)+"""-04-01' and '"""+str(tahun)+"""-04-30' then 1 else 0 end) as apr_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-05-01' and '"""+str(tahun)+"""-05-31' or imp.create_date::date between '"""+str(tahun)+"""-05-01' and '"""+str(tahun)+"""-05-31' then 1 else 0 end) as mei_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-06-01' and '"""+str(tahun)+"""-06-30' or imp.create_date::date between '"""+str(tahun)+"""-06-01' and '"""+str(tahun)+"""-06-30' then 1 else 0 end) as jun_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-07-01' and '"""+str(tahun)+"""-07-31' or imp.create_date::date between '"""+str(tahun)+"""-07-01' and '"""+str(tahun)+"""-07-31' then 1 else 0 end) as jul_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-08-01' and '"""+str(tahun)+"""-08-31' or imp.create_date::date between '"""+str(tahun)+"""-08-01' and '"""+str(tahun)+"""-08-31' then 1 else 0 end) as ags_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-09-01' and '"""+str(tahun)+"""-09-30' or imp.create_date::date between '"""+str(tahun)+"""-09-01' and '"""+str(tahun)+"""-09-30' then 1 else 0 end) as sep_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-10-01' and '"""+str(tahun)+"""-10-31' or imp.create_date::date between '"""+str(tahun)+"""-10-01' and '"""+str(tahun)+"""-10-31' then 1 else 0 end) as okt_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-11-01' and '"""+str(tahun)+"""-11-30' or imp.create_date::date between '"""+str(tahun)+"""-11-01' and '"""+str(tahun)+"""-11-30' then 1 else 0 end) as nov_tot,
                    sum(case when ss.create_date::date between '"""+str(tahun)+"""-12-01' and '"""+str(tahun)+"""-12-31' or imp.create_date::date between '"""+str(tahun)+"""-12-01' and '"""+str(tahun)+"""-12-31' then 1 else 0 end) as des_tot,

                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-01-31' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-01-31' then 1 else 0 end) as jan_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-02-28' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-02-28' then 1 else 0 end) as feb_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-03-31' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-03-31' then 1 else 0 end) as mar_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-04-30' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-04-30' then 1 else 0 end) as apr_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-05-31' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-05-31' then 1 else 0 end) as mei_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-06-30' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-06-30' then 1 else 0 end) as jun_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-07-31' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-07-31' then 1 else 0 end) as jul_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-08-31' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-08-31' then 1 else 0 end) as ags_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-09-30' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-09-30' then 1 else 0 end) as sep_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-10-31' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-10-31' then 1 else 0 end) as okt_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-11-30' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-11-30' then 1 else 0 end) as nov_kum,
                    max(case when ss.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-12-31' or imp.create_date::date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-12-31' then 1 else 0 end) as des_kum
                    
                from hr_employee e
                left join hr_department d on d.id = e.department_id
                --left join suggestion_system ss on ss.employee_id = e.id and ss.state not in ('draft','refuse')
                left join (                   
                    select 
                        ss.id,
                        ss.create_date::date,
                        e.id as employee_id,
                        e.name,
                        e.department_id as department_id,
                        ss.state
                    from hr_employee e 
                    left join suggestion_system ss on e.id = ss.employee_id
                    where ss.state not in ('refuse')
                    and ss.create_date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-12-31'
                ) ss on ss.employee_id = e.id
                left join (
                    select 
                        imp.id,
                        imp.create_date::date,
                        e.id as employee_id,
                        e.name,
                        e.department_id as department_id,
                        imp.state
                    from improvement_users_rel impu
                    left join hr_employee e on e.user_id = impu.team_id
                    left join dym_improvement imp on imp.id = impu.imp_id
                    where imp.state not in ('refuse')
                    and imp.create_date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-12-31'
                    union all
                    select 
                        imp.id,
                        imp.create_date::date,
                        e.id as employee_id,
                        e.name,
                        e.department_id as department_id,
                        imp.state
                    from hr_employee e 
                    left join dym_improvement imp on e.id = imp.pic
                    where imp.state not in ('refuse')
                    and imp.create_date between '"""+str(tahun)+"""-01-01' and '"""+str(tahun)+"""-12-31'
                ) imp on imp.employee_id = e.id
                where e.active = 't'
                and e.barcode is not null

                group by 
                    e.id,
                    e.name,
                    e.department_id,
                    d.name
            )
            select 
                d.name as department_name,
				com.name as company,                
                par.name as parent_department,
                jml.total_employee,
                coalesce(sum(z.jan_kum),0) as jan_kum,
                coalesce(sum(z.feb_kum),0) as feb_kum,
                coalesce(sum(z.mar_kum),0) as mar_kum,
                coalesce(sum(z.apr_kum),0) as apr_kum,
                coalesce(sum(z.mei_kum),0) as mei_kum,
                coalesce(sum(z.jun_kum),0) as jun_kum,
                coalesce(sum(z.jul_kum),0) as jul_kum,
                coalesce(sum(z.ags_kum),0) as ags_kum,
                coalesce(sum(z.sep_kum),0) as sep_kum,
                coalesce(sum(z.okt_kum),0) as okt_kum,
                coalesce(sum(z.nov_kum),0) as nov_kum,
                coalesce(sum(z.des_kum),0) as des_kum,

                /*PERCENTAGE*/
                coalesce(coalesce(sum(z.jan_kum),0)/jml.total_employee::float,0) as jan_kum_per,
                coalesce(coalesce(sum(z.feb_kum),0)/jml.total_employee::float,0) as feb_kum_per,
                coalesce(coalesce(sum(z.mar_kum),0)/jml.total_employee::float,0) as mar_kum_per,
                coalesce(coalesce(sum(z.apr_kum),0)/jml.total_employee::float,0) as apr_kum_per,
                coalesce(coalesce(sum(z.mei_kum),0)/jml.total_employee::float,0) as mei_kum_per,
                coalesce(coalesce(sum(z.jun_kum),0)/jml.total_employee::float,0) as jun_kum_per,
                coalesce(coalesce(sum(z.jul_kum),0)/jml.total_employee::float,0) as jul_kum_per,
                coalesce(coalesce(sum(z.ags_kum),0)/jml.total_employee::float,0) as ags_kum_per,
                coalesce(coalesce(sum(z.sep_kum),0)/jml.total_employee::float,0) as sep_kum_per,
                coalesce(coalesce(sum(z.okt_kum),0)/jml.total_employee::float,0) as okt_kum_per,
                coalesce(coalesce(sum(z.nov_kum),0)/jml.total_employee::float,0) as nov_kum_per,
                coalesce(coalesce(sum(z.des_kum),0)/jml.total_employee::float,0) as des_kum_per
                
            from hr_department d
            left join hr_department par on par.id = d.parent_id
            left join z on z.department_id = d.id
			left join res_company com on com.id = d.company_id
            left join (
                select d.id as department_id, d.name, count(e.id) as total_employee
                from hr_department d
                left join hr_employee e on e.department_id = d.id
                where e.active = 't' and e.barcode is not null
                group by d.id, d.name
            ) jml on jml.department_id = d.id
            where d.active = 't'
            and """+where_department+"""
            group by d.name, par.name , jml.total_employee, com.id
            order by des_kum_per desc
        """
        reports = [report_ss]

        datas2 = []
        for report in reports:
            _logger.info(query)
            self._cr.execute(query)
            # print(query_start)
            all_lines = self._cr.dictfetchall()
            # _logger.debug('All Lines '+str(all_lines))
            items = []

            if all_lines:
                datas = map(
                    lambda x: {
                        'no': 0,
                        'department_name': str(x['department_name']) if x['department_name'] != None else '',
                        'company': str(x['company']) if x['company'] != None else '',
                        'total_employee': int(x['total_employee']) if x['total_employee'] != None else 0,
                        'jan_kum': int(x['jan_kum']) if x['jan_kum'] != None else 0,
                        'feb_kum': int(x['feb_kum']) if x['feb_kum'] != None else 0,
                        'mar_kum': int(x['mar_kum']) if x['mar_kum'] != None else 0,
                        'apr_kum': int(x['apr_kum']) if x['apr_kum'] != None else 0,
                        'mei_kum': int(x['mei_kum']) if x['mei_kum'] != None else 0,
                        'jun_kum': int(x['jun_kum']) if x['jun_kum'] != None else 0,
                        'jul_kum': int(x['jul_kum']) if x['jul_kum'] != None else 0,
                        'ags_kum': int(x['ags_kum']) if x['ags_kum'] != None else 0,
                        'sep_kum': int(x['sep_kum']) if x['sep_kum'] != None else 0,
                        'okt_kum': int(x['okt_kum']) if x['okt_kum'] != None else 0,
                        'nov_kum': int(x['nov_kum']) if x['nov_kum'] != None else 0,
                        'des_kum': int(x['des_kum']) if x['des_kum'] != None else 0,
                        'jan_kum_per': x['jan_kum_per'] if x['jan_kum_per'] != None else 0,
                        'feb_kum_per': x['feb_kum_per'] if x['feb_kum_per'] != None else 0,
                        'mar_kum_per': x['mar_kum_per'] if x['mar_kum_per'] != None else 0,
                        'apr_kum_per': x['apr_kum_per'] if x['apr_kum_per'] != None else 0,
                        'mei_kum_per': x['mei_kum_per'] if x['mei_kum_per'] != None else 0,
                        'jun_kum_per': x['jun_kum_per'] if x['jun_kum_per'] != None else 0,
                        'jul_kum_per': x['jul_kum_per'] if x['jul_kum_per'] != None else 0,
                        'ags_kum_per': x['ags_kum_per'] if x['ags_kum_per'] != None else 0,
                        'sep_kum_per': x['sep_kum_per'] if x['sep_kum_per'] != None else 0,
                        'okt_kum_per': x['okt_kum_per'] if x['okt_kum_per'] != None else 0,
                        'nov_kum_per': x['nov_kum_per'] if x['nov_kum_per'] != None else 0,
                        'des_kum_per': x['des_kum_per'] if x['des_kum_per'] != None else 0,
                    },
                    all_lines)
                # _logger.info('Report '+str(datas))
                for p in datas:
                    datas2.append(p)
                # _logger.info('Report '+str(datas2))
                # reports = filter(lambda x: datas, [{'datas': datas}])

                if datas2 != []:
                    return datas2

    def generate_xlsx_report(self, workbook, data, lines):
        # _logger = logging.getLogger(__name__)

        # _logger.info('DISINI ')
        # _logger.info('DISINA '+str(lines))
        # _logger.info('DISINE '+str(data.get('reports')))
        department_ids = data.get('department_ids')
        tahun = data.get('tahun')


        datas = self.get_data(tahun, department_ids)

        row = 0
        col = 0

        sheet = workbook.add_worksheet("Report Suggestion System tahunan Percentage")
        bold = workbook.add_format({'bold': True})
        cell_format_int = workbook.add_format({'align': 'center',
                                            'valign': 'vcenter'})
        cell_format_int.set_num_format(1)
        header_format = workbook.add_format({'bold': True,
                                            'align': 'center',
                                            'valign': 'vcenter',
                                            'fg_color': '#fff89e',
                                            'border': 1})
        center_format = workbook.add_format({'align': 'center',
                                            'valign': 'vcenter'})

        right_format = workbook.add_format({'align': 'right',
                                            'valign': 'vcenter'})
        
        footer_format = workbook.add_format({'bold': True,
                                    'align': 'right',
                                    'valign': 'vcenter',
                                    'fg_color': '#fff89e'})

        sheet.set_column('B:C', 20)
        sheet.set_column('D:AB', 20)



        sheet.set_row(row + 3, 30)

        sheet.write(row, 0, 'Report Involvement', bold)
        sheet.write(row + 1, 0, 'Tahun : %s' % (tahun))
        sheet.write(row + 3, 0, 'No.', header_format)
        sheet.write(row + 3, 1, 'Department Name', header_format)
        sheet.write(row + 3, 2, 'Company', header_format)
        sheet.write(row + 3, 3, 'Total Employee', header_format)
        sheet.write(row + 3, 4, 'Januari Kumulatif', header_format)
        sheet.write(row + 3, 5, 'Februari Kumulatif', header_format)
        sheet.write(row + 3, 6, 'Maret Kumulatif', header_format)
        sheet.write(row + 3, 7, 'April Kumulatif', header_format)
        sheet.write(row + 3, 8, 'Mei Kumulatif', header_format)
        sheet.write(row + 3, 9, 'Juni Kumulatif', header_format)
        sheet.write(row + 3, 10, 'Juli Kumulatif', header_format)
        sheet.write(row + 3, 11, 'Agustus Kumulatif', header_format)
        sheet.write(row + 3, 12, 'September Kumulatif', header_format)
        sheet.write(row + 3, 13, 'Oktober Kumulatif', header_format)
        sheet.write(row + 3, 14, 'November Kumulatif', header_format)
        sheet.write(row + 3, 15, 'Desember Kumulatif', header_format)
        sheet.write(row + 3, 16, 'Januari Percentage', header_format)
        sheet.write(row + 3, 17, 'Februari Percentage', header_format)
        sheet.write(row + 3, 18, 'Maret Percentage', header_format)
        sheet.write(row + 3, 19, 'April Percentage', header_format)
        sheet.write(row + 3, 20, 'Mei Percentage', header_format)
        sheet.write(row + 3, 21, 'Juni Percentage', header_format)
        sheet.write(row + 3, 22, 'Juli Percentage', header_format)
        sheet.write(row + 3, 23, 'Agustus Percentage', header_format)
        sheet.write(row + 3, 24, 'September Percentage', header_format)
        sheet.write(row + 3, 25, 'Oktober Percentage', header_format)
        sheet.write(row + 3, 26, 'November Percentage', header_format)
        sheet.write(row + 3, 27, 'Desember Percentage', header_format)
        
        row += 4
        no = 1
        total_ss = 0
        total_nqi = 0
        if datas:
            for x in datas:
                # _logger.info('OBJ '+str(x))
                sheet.write(row, 0, no, center_format)


                sheet.write(row, 1, x['department_name'])
                sheet.write(row, 2, x['company'])
                sheet.write(row, 3, x['total_employee'], center_format)
                sheet.write(row, 4, x['jan_kum'], center_format)
                sheet.write(row, 5, x['feb_kum'], center_format)
                sheet.write(row, 6, x['mar_kum'], center_format)
                sheet.write(row, 7, x['apr_kum'], center_format)
                sheet.write(row, 8, x['mei_kum'], center_format)
                sheet.write(row, 9, x['jun_kum'], center_format)
                sheet.write(row, 10, x['jul_kum'], center_format)
                sheet.write(row, 11, x['ags_kum'], center_format)
                sheet.write(row, 12, x['sep_kum'], center_format)
                sheet.write(row, 13, x['okt_kum'], center_format)
                sheet.write(row, 14, x['nov_kum'], center_format)
                sheet.write(row, 15, x['des_kum'], center_format)
                sheet.write(row, 16, round(x['jan_kum_per']*100,2), center_format)
                sheet.write(row, 17, round(x['feb_kum_per']*100,2), center_format)
                sheet.write(row, 18, round(x['mar_kum_per']*100,2), center_format)
                sheet.write(row, 19, round(x['apr_kum_per']*100,2), center_format)
                sheet.write(row, 20, round(x['mei_kum_per']*100,2), center_format)
                sheet.write(row, 21, round(x['jun_kum_per']*100,2), center_format)
                sheet.write(row, 22, round(x['jul_kum_per']*100,2), center_format)
                sheet.write(row, 23, round(x['ags_kum_per']*100,2), center_format)
                sheet.write(row, 24, round(x['sep_kum_per']*100,2), center_format)
                sheet.write(row, 25, round(x['okt_kum_per']*100,2), center_format)
                sheet.write(row, 26, round(x['nov_kum_per']*100,2), center_format)
                sheet.write(row, 27, round(x['des_kum_per']*100,2), center_format)



            
                row += 1
                no += 1
            
            sheet.write(row, 3,  '=SUM(D5:D'+str(row)+')', footer_format)
            sheet.write(row, 4,  '=SUM(E5:E'+str(row)+')', footer_format)
            sheet.write(row, 5,  '=SUM(F5:F'+str(row)+')', footer_format)
            sheet.write(row, 6,  '=SUM(G5:G'+str(row)+')', footer_format)
            sheet.write(row, 7,  '=SUM(H5:H'+str(row)+')', footer_format)
            sheet.write(row, 8,  '=SUM(I5:I'+str(row)+')', footer_format)
            sheet.write(row, 9, '=SUM(J5:J'+str(row)+')', footer_format)
            sheet.write(row, 10, '=SUM(K5:K'+str(row)+')', footer_format)
            sheet.write(row, 11, '=SUM(L5:L'+str(row)+')', footer_format)
            sheet.write(row, 12, '=SUM(M5:M'+str(row)+')', footer_format)
            sheet.write(row, 13, '=SUM(N5:N'+str(row)+')', footer_format)
            sheet.write(row, 14, '=SUM(O5:O'+str(row)+')', footer_format)
            sheet.write(row, 15, '=SUM(P5:P'+str(row)+')', footer_format)
            sheet.write(row, 16, '=SUM(Q5:Q'+str(row)+')', footer_format)
            sheet.write(row, 17, '=SUM(R5:Q'+str(row)+')', footer_format)
            sheet.write(row, 18, '=SUM(S5:Q'+str(row)+')', footer_format)
            sheet.write(row, 19, '=SUM(T5:Q'+str(row)+')', footer_format)
            sheet.write(row, 20, '=SUM(U5:Q'+str(row)+')', footer_format)
            sheet.write(row, 21, '=SUM(V5:Q'+str(row)+')', footer_format)
            sheet.write(row, 22, '=SUM(W5:Q'+str(row)+')', footer_format)
            sheet.write(row, 23, '=SUM(X5:Q'+str(row)+')', footer_format)
            sheet.write(row, 24, '=SUM(Y5:Q'+str(row)+')', footer_format)
            sheet.write(row, 25, '=SUM(Z5:Q'+str(row)+')', footer_format)
            sheet.write(row, 26, '=SUM(AA5:Q'+str(row)+')', footer_format)
            sheet.write(row, 27, '=SUM(AB5:Q'+str(row)+')', footer_format)


            sheet.write(row + 1, 0, None)
            sheet.write(row + 2, 0,
                        time.strftime('%Y-%m-%d %H:%M:%S') + ' ' + str(self.env['res.users'].browse(self._uid).name))
        else:
            sheet.write(row, 0, 'No Data Found')
            sheet.write(row + 3, 0,
                        time.strftime('%Y-%m-%d %H:%M:%S') + ' ' + str(self.env['res.users'].browse(self._uid).name))