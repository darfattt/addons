package com.darfat.ntt.bkd.absen.entity;

import java.math.BigInteger;

public class CheckinoutRecap {
    private String nip;
    private String tanggal;
    private String datang;
    private String pulang;
    private String periode;
    private String periode_tahun;
    private String periode_bulan;
    private Integer jam_datang;
    private Integer menit_datang;
    private Integer jam_pulang;
    private Integer menit_pulang;
    private BigInteger menit_kerja;
    private BigInteger jam_kerja;

    public CheckinoutRecap(){}
    public CheckinoutRecap(String nip){
        this.setNip(nip);
    }


    public String getNip() {
        return nip;
    }

    public void setNip(String nip) {
        this.nip = nip;
    }

    public String getTanggal() {
        return tanggal;
    }

    public void setTanggal(String tanggal) {
        this.tanggal = tanggal;
    }

    public String getDatang() {
        return datang;
    }

    public void setDatang(String datang) {
        this.datang = datang;
    }

    public String getPulang() {
        return pulang;
    }

    public void setPulang(String pulang) {
        this.pulang = pulang;
    }

    public String getPeriode() {
        return periode;
    }

    public void setPeriode(String periode) {
        this.periode = periode;
    }


    public String getPeriode_tahun() {
        return periode_tahun;
    }

    public void setPeriode_tahun(String periode_tahun) {
        this.periode_tahun = periode_tahun;
    }

    public String getPeriode_bulan() {
        return periode_bulan;
    }

    public void setPeriode_bulan(String periode_bulan) {
        this.periode_bulan = periode_bulan;
    }

    public Integer getJam_datang() {
        return jam_datang;
    }

    public void setJam_datang(Integer jam_datang) {
        this.jam_datang = jam_datang;
    }

    public Integer getMenit_datang() {
        return menit_datang;
    }

    public void setMenit_datang(Integer menit_datang) {
        this.menit_datang = menit_datang;
    }

    public Integer getJam_pulang() {
        return jam_pulang;
    }

    public void setJam_pulang(Integer jam_pulang) {
        this.jam_pulang = jam_pulang;
    }

    public Integer getMenit_pulang() {
        return menit_pulang;
    }

    public void setMenit_pulang(Integer menit_pulang) {
        this.menit_pulang = menit_pulang;
    }

    public BigInteger getMenit_kerja() {
        return menit_kerja;
    }

    public void setMenit_kerja(BigInteger menit_kerja) {
        this.menit_kerja = menit_kerja;
    }

    public BigInteger getJam_kerja() {
        return jam_kerja;
    }

    public void setJam_kerja(BigInteger jam_kerja) {
        this.jam_kerja = jam_kerja;
    }
}
