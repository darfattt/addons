package com.darfat.ntt.bkd.absen.process.skp;

import com.darfat.ntt.bkd.absen.entity.CheckinoutRecap;

import com.darfat.ntt.bkd.absen.sync.entity.Recap;
import com.darfat.ntt.bkd.absen.sync.repository.RecapRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.stereotype.Component;
import java.util.List;
import java.util.Map;
import java.util.stream.Collectors;

@Component
public class AbsenceRecapitulation {

    private static final Logger log = LoggerFactory.getLogger(AbsenceRecapitulation.class);

    @Autowired
    RecapRepository recapRepository;


    public void doRecapitulationByPeriod(String period){
        List<CheckinoutRecap> list = null;//checkinoutSQLQuery.getRecap(period);
        if(list==null){
            return;
        }
        log.info("data size : {}",list.size());

        Map<String, Long> counting = list.stream().collect(
                Collectors.groupingBy(CheckinoutRecap::getNip, Collectors.counting()));


        for(CheckinoutRecap data: list){
            Recap recap = new Recap(data.getNip(),data.getPeriode_tahun(),data.getPeriode_bulan());
            recap.setJumlahMasukKerja(Integer.valueOf(Math.toIntExact(counting.get(recap.getNip()))));
            recapRepository.save(recap);
        }
    }


}
