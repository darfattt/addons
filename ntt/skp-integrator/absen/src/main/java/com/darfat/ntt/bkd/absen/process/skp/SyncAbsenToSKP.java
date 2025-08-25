package com.darfat.ntt.bkd.absen.process.skp;

import com.darfat.ntt.bkd.absen.sync.entity.Recap;
import com.darfat.ntt.bkd.absen.sync.repository.RecapRepository;
import org.apache.xmlrpc.XmlRpcException;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.scheduling.annotation.Async;
import org.springframework.stereotype.Component;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.net.MalformedURLException;
import java.util.ArrayList;
import java.util.List;

import static java.util.Arrays.asList;

@Component
public class SyncAbsenToSKP {

    private static final Logger log = LoggerFactory.getLogger(SyncAbsenToSKP.class);

    private final RecapRepository recapRepository;

    private final OdooProcess odooProcess;

    public SyncAbsenToSKP(RecapRepository recapRepository,OdooProcess odooProcess){
        this.recapRepository = recapRepository;
        this.odooProcess = odooProcess;
    }
    public void sync() throws XmlRpcException, MalformedURLException {
        log.info("Sync started");
        List<Recap> list = (List<Recap>) recapRepository.findAllByState("new");
        if(list==null){
            log.info("no data found");
            return;
        }
        log.info("data size {} ",list.size());
        for(Recap recap : list){
            log.info("{} ",recap);
            log.info("insert to server....");
            odooProcess.insert(asList(recap.map()));
            recap.setState("done");
            recapRepository.save(recap);
        }
        log.info("done insert to server....");
    }

    private void updateStatus(List<Recap> list){
        for(Recap recap : list) {
            recap.setState("done");
            recapRepository.save(recap);
        }
    }
}
