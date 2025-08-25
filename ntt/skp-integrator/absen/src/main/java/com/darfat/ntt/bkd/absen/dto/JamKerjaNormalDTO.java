package com.darfat.ntt.bkd.absen.dto;

import com.fasterxml.jackson.annotation.JsonProperty;

import java.io.Serializable;

public class JamKerjaNormalDTO implements Serializable {
    private static final long serialVersionUID = 1L;

    @JsonProperty("H")
    private Integer H;
    @JsonProperty("i")
    private Integer i;
    @JsonProperty("s")
    private Integer s;

    public Integer getH() {
        return H;
    }

    public void setH(Integer h) {
        H = h;
    }

    public Integer getI() {
        return i;
    }

    public void setI(Integer i) {
        this.i = i;
    }

    public Integer getS() {
        return s;
    }

    public void setS(Integer s) {
        this.s = s;
    }
}
