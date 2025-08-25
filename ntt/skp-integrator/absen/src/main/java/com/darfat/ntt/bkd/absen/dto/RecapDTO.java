package com.darfat.ntt.bkd.absen.dto;

import com.darfat.ntt.bkd.absen.sync.entity.Recap;
import com.fasterxml.jackson.annotation.JsonProperty;

import java.io.Serializable;

public class RecapDTO implements Serializable {
    private static final long serialVersionUID = 1L;

    @JsonProperty("data")
    private RecapDataDTO data;


    public RecapDataDTO getData() {
        return data;
    }

    public void setData(RecapDataDTO data) {
        this.data = data;
    }

    public Recap toRecap(){
        Recap recap = new Recap(data.getNip(),data.getPeriodeTahun(),data.getPeriodeBulan());
        recap.setJumlahMasukKerja(data.getJumlahMasukKerja());
        recap.setJumlahDinasLuar(data.getJumlahDinasLuar());
        recap.setJumlahDiklat(data.getJumlahDiklat());
        recap.setJumlahHadirApelPagi(data.getJumlahHadirApelPagi());
        recap.setJumlahJamKerjaNormal(data.getJumlahJamKerjaNormal().getH());
        return recap;
    }
}
