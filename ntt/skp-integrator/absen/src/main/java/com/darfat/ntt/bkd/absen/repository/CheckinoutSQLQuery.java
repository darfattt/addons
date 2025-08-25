package com.darfat.ntt.bkd.absen.repository;

import com.darfat.ntt.bkd.absen.entity.CheckinoutRecap;
import org.hibernate.transform.Transformers;
import javax.persistence.EntityManager;
import javax.persistence.EntityManagerFactory;
import javax.persistence.Query;
import java.util.List;

public class CheckinoutSQLQuery {

    EntityManagerFactory entityManagerFactory;


    private final String mainSql = "select  " +
            "u.nip, " +
            "tanggal, " +
            "datang, " +
            "pulang, " +
            "periode,periode_tahun,periode_bulan, " +
            "EXTRACT(HOUR FROM datang) jam_datang ,  " +
            "EXTRACT(MINUTE FROM datang) menit_datang, " +
            "EXTRACT(HOUR FROM pulang) jam_pulang ,  " +
            "EXTRACT(MINUTE FROM pulang) menit_pulang, " +
            "CAST( TIME_TO_SEC(TIMEDIFF(pulang,datang)) / 60 as int ) menit_kerja, " +
            "CAST( TIME_TO_SEC(TIMEDIFF(pulang,datang)) / 60 / 60 as int) jam_kerja"+
            " from ( " +
            " select userid,tanggal,periode,periode_tahun,periode_bulan, " +
            " CAST( min(checktime) as char) datang , " +
            " CAST( max(checktime) as char) pulang  " +
            "  from ( " +
            " select userid,checktime, " +
            " DATE_FORMAT(checktime, \"%d-%m-%Y\") tanggal, " +
            " CAST( EXTRACT(YEAR_MONTH  FROM checktime) as char) periode, " +
            " CAST( EXTRACT(YEAR FROM checktime) as char) periode_tahun, " +
            " CAST( EXTRACT(MONTH FROM checktime) as char) periode_bulan, " +
            " checktype " +
            " from checkinout  " +
            " where EXTRACT(YEAR_MONTH  FROM checktime) = :periode " +
            " ) x " +
            "  group by userid,tanggal,periode " +
            " ) y " +
            " left join userinfo u on u.userid = y.userid " +
            "   where u.nip is not null " +
            "  ";

    public  List<CheckinoutRecap> getRecap(String periode) {

        EntityManager em = entityManagerFactory.createEntityManager();

        try {

            Query q = em.createNativeQuery(mainSql);
            q.setParameter("periode", periode);

            List<CheckinoutRecap> l = q.unwrap( org.hibernate.query.Query.class )
                    .setResultTransformer( Transformers.aliasToBean( CheckinoutRecap.class ) )
                    .getResultList();
//             = q.getResultList();
            return l;
        } finally {
            em.close();
        }
    }

}
