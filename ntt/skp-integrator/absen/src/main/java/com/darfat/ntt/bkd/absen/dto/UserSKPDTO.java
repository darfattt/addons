package com.darfat.ntt.bkd.absen.dto;

import java.io.Serializable;

public class UserSKPDTO implements Serializable {
    private static final long serialVersionUID = 1L;

    private String nip;
    private String name;

    @Override
    public String toString() {
        return "UserSKPDTO{" +
                ", nip='" + getNip() + '\'' +
                ", name='" + getName() + '\'' +

                '}';
    }
    public UserSKPDTO(String nip){
        this.nip = nip;
    }
    public UserSKPDTO(String nip,String name){
        this.nip = nip;
        this.name = name;
    }
    public String getNip() {
        return nip;
    }

    public void setNip(String nip) {
        this.nip = nip;
    }


    public String getName() {
        return name;
    }

    public void setName(String name) {
        this.name = name;
    }
}
