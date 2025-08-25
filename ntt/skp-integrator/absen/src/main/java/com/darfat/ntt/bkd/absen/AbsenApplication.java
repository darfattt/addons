package com.darfat.ntt.bkd.absen;

import com.darfat.ntt.bkd.absen.process.skp.AbsenceAPIRecapitulation;
import com.darfat.ntt.bkd.absen.process.skp.OdooProcess;
import com.darfat.ntt.bkd.absen.process.skp.SyncAbsenToSKP;
import com.darfat.ntt.bkd.absen.service.AbsenceAPI;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.scheduling.annotation.EnableScheduling;


@SpringBootApplication
@EnableScheduling
public class AbsenApplication {

	private static final Logger log = LoggerFactory.getLogger(AbsenApplication.class);


	@Autowired
	AbsenceAPI absenceAPI;

	@Autowired
	private AbsenceAPIRecapitulation absenceAPIRecapitulation;

	@Autowired
	OdooProcess odooProcess;

	@Autowired
	private SyncAbsenToSKP syncAbsenToSKP;


	public static void main(String[] args) {
		log.info("Start Application...");
		SpringApplication.run(AbsenApplication.class, args);

	}

	//@Override
	public void run(String... args) throws Exception{

		log.info("Run testing...");

	}

}
