package com.darfat.ntt.bkd.absen.dto;

import com.fasterxml.jackson.annotation.JsonProperty;

import javax.persistence.*;
import java.io.Serializable;
import java.util.HashMap;
import java.util.Map;

public class RecapDataDTO implements Serializable {
    private static final long serialVersionUID = 1L;

    private String notes;
    private String nip;
    private String nama;

    @JsonProperty("periode_tahun")
    private String periodeTahun;
    @JsonProperty("periode_bulan")
    private String periodeBulan;

    @JsonProperty("hadir_apel_pagi")
    private Integer jumlahHadirApelPagi;

    @JsonProperty("jumlah_hadir_upacara_hari_besar")
    private Integer jumlahHadirUpacaraHariBesar;

    @JsonProperty("jumlah_diklat")
    private Integer jumlahDiklat;

    @JsonProperty("jumlah_masuk_kerja")
    private Integer jumlahMasukKerja;

    @JsonProperty("jumlah_jam_kerja_tambahan")
    private Integer jumlahJamKerjaTambahan;

    @JsonProperty("jumlah_dinas_luar")
    private Integer jumlahDinasLuar;

    @JsonProperty("jumlah_jam_kerja")
    private JamKerjaNormalDTO jumlahJamKerjaNormal;

    @JsonProperty("state")
    private String state;

    public RecapDataDTO() {
    }

    public RecapDataDTO(String nip) {
        this.setNip(nip);
    }

    public RecapDataDTO(String nip, String periodeTahun, String periodeBulan) {
        this.setNip(nip);
        this.periodeTahun = periodeTahun;
        this.periodeBulan = periodeBulan;
        this.state = "new";
    }

    @Override
    public String toString() {
        return "Recap{" +
                ", nip='" + getNip() + '\'' +
                ", state='" + getState() + '\'' +
                ", periodeTahun='" + getPeriodeTahun() + '\'' +
                ", periodeBulan='" + getPeriodeBulan() + '\'' +
                '}';
    }


    public String getNotes() {
        return notes;
    }

    public void setNotes(String notes) {
        this.notes = notes;
    }

    public String getNip() {
        return nip;
    }

    public void setNip(String nip) {
        this.nip = nip;
    }

    public String getPeriodeTahun() {
        return periodeTahun;
    }

    public void setPeriodeTahun(String periodeTahun) {
        this.periodeTahun = periodeTahun;
    }

    public String getPeriodeBulan() {
        return periodeBulan;
    }

    public void setPeriodeBulan(String periodeBulan) {
        this.periodeBulan = periodeBulan;
    }

    public String getState() {
        return state;
    }

    public void setState(String state) {
        this.state = state;
    }

    public Integer getJumlahHadirApelPagi() {
        return jumlahHadirApelPagi;
    }

    public void setJumlahHadirApelPagi(Integer jumlahHadirApelPagi) {
        this.jumlahHadirApelPagi = jumlahHadirApelPagi;
    }

    public Integer getJumlahHadirUpacaraHariBesar() {
        return jumlahHadirUpacaraHariBesar;
    }

    public void setJumlahHadirUpacaraHariBesar(Integer jumlahHadirUpacaraHariBesar) {
        this.jumlahHadirUpacaraHariBesar = jumlahHadirUpacaraHariBesar;
    }

    public Integer getJumlahDiklat() {
        return jumlahDiklat;
    }

    public void setJumlahDiklat(Integer jumlahDiklat) {
        this.jumlahDiklat = jumlahDiklat;
    }

    public Integer getJumlahMasukKerja() {
        return jumlahMasukKerja;
    }

    public void setJumlahMasukKerja(Integer jumlahMasukKerja) {
        this.jumlahMasukKerja = jumlahMasukKerja;
    }

    public Integer getJumlahJamKerjaTambahan() {
        return jumlahJamKerjaTambahan;
    }

    public void setJumlahJamKerjaTambahan(Integer jumlahJamKerjaTambahan) {
        this.jumlahJamKerjaTambahan = jumlahJamKerjaTambahan;
    }

    public Integer getJumlahDinasLuar() {
        return jumlahDinasLuar;
    }

    public void setJumlahDinasLuar(Integer jumlahDinasLuar) {
        this.jumlahDinasLuar = jumlahDinasLuar;
    }



    public String getNama() {
        return nama;
    }

    public void setNama(String nama) {
        this.nama = nama;
    }

    public JamKerjaNormalDTO getJumlahJamKerjaNormal() {
        return jumlahJamKerjaNormal;
    }

    public void setJumlahJamKerjaNormal(JamKerjaNormalDTO jumlahJamKerjaNormal) {
        this.jumlahJamKerjaNormal = jumlahJamKerjaNormal;
    }
}
