package com.darfat.ntt.bkd.absen.scheduler.job;


import com.darfat.ntt.bkd.absen.process.skp.AbsenceAPIRecapitulation;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import java.time.Instant;
import java.time.Period;
import java.time.ZoneId;
import java.time.ZonedDateTime;

@ConditionalOnProperty(value = "job.retreivedata", matchIfMissing = false)
@Component
public class RetrieveDataJob {
    private static final Logger log = LoggerFactory.getLogger(RetrieveDataJob.class);

    @Autowired
    private AbsenceAPIRecapitulation absenceAPIRecapitulation;

    @Scheduled(cron = "${job.retreivedata}")
    public void run() throws Exception {
        log.info("Retrieve data job running");
        ZoneId z = ZoneId.systemDefault();
        ZonedDateTime zdt = ZonedDateTime.now(z);
        log.info("Date         {}" , zdt.toLocalDate());
        log.info("Year         {}" , zdt.getYear());
        log.info("Month        {}" , zdt.getMonthValue());
        if(isActive()) {
            absenceAPIRecapitulation.doRecapitulationByPeriod(String.valueOf(zdt.getYear()), String.valueOf(zdt.getMonthValue()));
        }
        log.info("job done...");
    }

    private boolean isActive(){
//        Instant instant = Instant.parse("2019-12-15T18:35:24.00Z");
//        log.info("Active Date: {}",instant);
//        Instant iex = instant.plus(Period.ofDays(7));
//        log.info("Expired Date: {}",iex);
//        if(Instant.now().isAfter(iex)){
//            log.info("expired");
//            return false;
//        } else {
//            log.info("avl");
//            return true;
//        }
        return true;
    }
}
