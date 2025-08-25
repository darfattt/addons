package com.darfat.ntt.bkd.absen.sync.repository;

import com.darfat.ntt.bkd.absen.sync.entity.Recap;
import org.springframework.data.jpa.repository.Modifying;
import org.springframework.data.repository.CrudRepository;
import org.springframework.stereotype.Repository;

import javax.transaction.Transactional;
import java.util.List;

@Repository
public interface RecapRepository extends CrudRepository<Recap, Long>  {

        List<Recap> findByNip(String nip);
        List<Recap> findAllByState(String state);
        List<Recap> findByPeriodeTahunAndPeriodeBulan(String tahun,String bulan);

        @Transactional
        @Modifying
        List<Recap> deleteByPeriodeTahunAndPeriodeBulanAndState(String tahun,String bulan,String state);
}
