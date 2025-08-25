package com.darfat.ntt.bkd.absen.service;

import com.darfat.ntt.bkd.absen.dto.RecapDTO;
import org.slf4j.Logger;
import org.slf4j.LoggerFactory;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.core.env.Environment;
import org.springframework.http.*;
import org.springframework.stereotype.Component;
import org.springframework.web.client.RestTemplate;

import java.util.ArrayList;
import java.util.Arrays;
import java.util.Collections;
import java.util.List;

@Component
public class AbsenceAPI {


    @Autowired
    private Environment environment;

    private static final Logger log = LoggerFactory.getLogger(AbsenceAPI.class);

    protected RestTemplate template;
    protected HttpHeaders headers;
//
//    private static String baseUrl="http://LT-022:8081/";
//    private static String getAbsen="test/{period}";

    public AbsenceAPI(){
        buildRestTemplate();
    }

    private void buildRestTemplate(){
        template = new RestTemplate();
        // create headers
        headers = new HttpHeaders();
        // set `content-type` header
        headers.setContentType(MediaType.APPLICATION_JSON);
        // set `accept` header
        headers.setAccept(Collections.singletonList(MediaType.APPLICATION_JSON));
    }

    public List<RecapDTO> getRecap(String period){
        // build the request
        //headers.set("Authorization", "Bearer " +cadToken);
        String baseUrl = environment.getProperty("application.api.baseurl");
        String getAbsen = environment.getProperty("application.api.resource.get-absendata");
        HttpEntity request = new HttpEntity(headers);
        ResponseEntity<RecapDTO[]> response = template.exchange(baseUrl.concat(getAbsen).replace("{period}",period), HttpMethod.GET, request, RecapDTO[].class, 1);
        log.info("Query Response [{}]", response);
        return new ArrayList<>(Arrays.asList(response.getBody()));
    }

    public RecapDTO getRecap(String nip,String periodeTahun,String periodeBulan){
        String baseUrl = environment.getProperty("application.api.baseurl");
        String getAbsen = environment.getProperty("application.api.resource.get-absensingledata");
        HttpEntity request = new HttpEntity(headers);
        String url = baseUrl.concat(getAbsen).replace("{nip}",nip).replace("{periodeTahun}",periodeTahun).replace("{periodeBulan}",periodeBulan);
        log.info("invoke url {}",url);
        ResponseEntity<RecapDTO> response = template.exchange(url,
                HttpMethod.GET, request, RecapDTO.class, 1);
        log.info("Query Response [{}]", response);
        return response.getBody();
    }


}
