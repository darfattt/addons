package com.darfat.ntt.bkd.absen.process.skp;

import com.darfat.ntt.bkd.absen.dto.RecapDTO;
import com.darfat.ntt.bkd.absen.dto.UserSKPDTO;
import com.darfat.ntt.bkd.absen.entity.CheckinoutRecap;
import com.darfat.ntt.bkd.absen.service.AbsenceAPI;
import com.darfat.ntt.bkd.absen.sync.entity.Recap;
import com.darfat.ntt.bkd.absen.sync.repository.RecapRepository;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.dao.DataIntegrityViolationException;
import org.springframework.stereotype.Component;

import javax.persistence.UniqueConstraint;
import java.util.List;
import java.util.Map;
import java.util.concurrent.ExecutionException;
import java.util.stream.Collectors;

@Component
public class AbsenceAPIRecapitulation {

    private static final Logger log = LoggerFactory.getLogger(AbsenceAPIRecapitulation.class);

    @Autowired
    RecapRepository recapRepository;

    @Autowired
    AbsenceAPI absenceAPI;

    @Autowired
    OdooProcess odooProcess;

    public void doRecapitulationByPeriod(String tahun,String bulan) throws Exception{
        List<UserSKPDTO> users = odooProcess.getEmployee();
        if(users==null){
            return;
        }
        log.info("user data size : {}",users.size());
        // cleanData(tahun,bulan);
        for(UserSKPDTO userDTO: users){
            try {
                if(userDTO.getNip() != null){
                    doRecapitulationByNip(userDTO.getNip(), tahun, bulan);
                }
            } catch (Exception ex){
                log.error("ex {} ",ex.getMessage());
            }
        }
    }

    public void doRecapitulationByNip(String nip,String tahun,String bulan)  {
        RecapDTO dto = null ;
        try{
            dto = absenceAPI.getRecap(nip,tahun,bulan);
        } catch (Exception ex){
            log.error("error when invoke api... {}");
        }
        if(dto==null){
            log.info("dto null.");
            return;
        }

        try {
            Recap recap = dto.toRecap();
            log.info("Insert recap : {} ", recap);
            recap.setNotes("insert automation....");
            recapRepository.save(recap);
        } catch (DataIntegrityViolationException dve){
            log.error("constraint error....  \ncontinue to next record");
            //dve.printStackTrace();
        } catch (Exception ex){
            log.error("exception error {} ",ex.getMessage());
            ex.printStackTrace();
        }
    }

    public void cleanData(String tahun,String bulan){
        recapRepository.deleteByPeriodeTahunAndPeriodeBulanAndState(tahun,bulan,"new");
    }


}
