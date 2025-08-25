package com.darfat.ntt.bkd.absen.scheduler.job;


import com.darfat.ntt.bkd.absen.process.skp.SyncAbsenToSKP;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.autoconfigure.condition.ConditionalOnProperty;
import org.springframework.scheduling.annotation.Scheduled;
import org.springframework.stereotype.Component;

import java.time.Instant;
import java.time.Period;

@ConditionalOnProperty(value = "job.synctoskp", matchIfMissing = false)
@Component
public class SyncToSKPJob {
    private static final Logger log = LoggerFactory.getLogger(SyncToSKPJob.class);

    @Autowired
    private SyncAbsenToSKP syncAbsenToSKP;

    @Scheduled(cron = "${job.synctoskp}")
    public void run() throws Exception {
        log.info("SyncToSKPJob job running");
        if(isActive()){
            syncAbsenToSKP.sync();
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
