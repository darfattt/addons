package com.darfat.ntt.bkd.absen.sync.entity;

import com.fasterxml.jackson.annotation.JsonProperty;

import javax.persistence.*;
import java.io.Serializable;
import java.util.HashMap;
import java.util.Map;

@Entity
@Cacheable(false)
@Table(name="recap")
public class Recap implements Serializable {
    private static final long serialVersionUID = 1L;


    @Id
    @GeneratedValue(strategy = GenerationType.IDENTITY)
    private Long id;
    private String notes;
    private String nip;
    @Column(name="periode_tahun")
    @JsonProperty("periode_tahun")
    private String periodeTahun;
    @Column(name="periode_bulan")
    @JsonProperty("periode_bulan")
    private String periodeBulan;

    @Column(name="jumlah_hadir_apel_pagi")
    @JsonProperty("jumlah_hadir_apel_pagi")
    private Integer jumlahHadirApelPagi;

    @Column(name="jumlah_hadir_upacara_hari_besar")
    @JsonProperty("jumlah_hadir_upacara_hari_besar")
    private Integer jumlahHadirUpacaraHariBesar;

    @Column(name="jumlah_diklat")
    @JsonProperty("jumlah_diklat")
    private Integer jumlahDiklat;

    @Column(name="jumlah_masuk_kerja")
    @JsonProperty("jumlah_masuk_kerja")
    private Integer jumlahMasukKerja;

    @Column(name="jumlah_jam_kerja_tambahan")
    @JsonProperty("jumlah_jam_kerja_tambahan")
    private Integer jumlahJamKerjaTambahan;

    @Column(name="jumlah_dinas_luar")
    @JsonProperty("jumlah_dinas_luar")
    private Integer jumlahDinasLuar;

    @Column(name="jumlah_jam_kerja_normal")
    @JsonProperty("jumlah_jam_kerja_normal")
    private Integer jumlahJamKerjaNormal;

    @Column(name="state")
    @JsonProperty("state")
    private String state;

    public Recap() {
    }

    public Recap(String nip) {
        this.setNip(nip);
    }

    public Recap(String nip,String periodeTahun,String periodeBulan) {
        this.setNip(nip);
        this.periodeTahun = periodeTahun;
        this.periodeBulan = periodeBulan;
        this.state = "new";
        this.jumlahHadirUpacaraHariBesar = 0;
        this.jumlahJamKerjaTambahan = 0;
        this.jumlahJamKerjaNormal =0;
        this.setJumlahMasukKerja(0);
        this.setJumlahDinasLuar(0);
        this.setJumlahDiklat(0);
        this.setJumlahHadirApelPagi(0);
        this.setJumlahJamKerjaNormal(0);
    }

    @Override
    public String toString() {
        return "Recap{" +
                "id=" + getId() +
                ", nip='" + getNip() + '\'' +
                ", state='" + getState() + '\'' +
                ", periodeTahun='" + getPeriodeTahun() + '\'' +
                ", periodeBulan='" + getPeriodeBulan() + '\'' +
                '}';
    }

    public Map map(){
        Map recap = new HashMap<>();
        recap.put("nip",this.nip);
        recap.put("periode_tahun",this.periodeTahun);
        recap.put("periode_bulan",this.periodeBulan);
        recap.put("target_period_year",this.periodeTahun);
        recap.put("target_period_month",this.periodeBulan);
        recap.put("jumlah_masuk_kerja", this.getJumlahMasukKerja());
        recap.put("jumlah_dinas_luar", this.getJumlahDinasLuar());
        recap.put("jumlah_diklat", this.getJumlahDiklat());
        recap.put("jumlah_jam_kerja_normal", this.getJumlahJamKerjaNormal());
        recap.put("jumlah_jam_kerja_tambahan", this.getJumlahJamKerjaTambahan());
        recap.put("jumlah_hadir_apel_pagi", this.getJumlahHadirApelPagi());
        recap.put("jumlah_hadir_upacara_hari_besar", this.getJumlahHadirUpacaraHariBesar());
        recap.put("state", this.getState());
        recap.put("notes",this.notes);
        return recap;

    }
    public Long getId() {
        return id;
    }

    public void setId(Long id) {
        this.id = id;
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

    public Integer getJumlahJamKerjaNormal() {
        return jumlahJamKerjaNormal;
    }

    public void setJumlahJamKerjaNormal(Integer jumlahJamKerjaNormal) {
        this.jumlahJamKerjaNormal = jumlahJamKerjaNormal;
    }
}
