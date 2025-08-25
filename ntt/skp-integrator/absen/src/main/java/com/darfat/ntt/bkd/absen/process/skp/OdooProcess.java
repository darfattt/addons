package com.darfat.ntt.bkd.absen.process.skp;

import com.darfat.ntt.bkd.absen.dto.UserSKPDTO;
import org.apache.xmlrpc.XmlRpcException;
import org.apache.xmlrpc.client.XmlRpcClient;
import org.apache.xmlrpc.client.XmlRpcClientConfigImpl;
import org.springframework.stereotype.Component;


import java.net.MalformedURLException;
import java.net.URL;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;

import static java.util.Arrays.asList;

@Component
public class OdooProcess {
    final String tableName = "project.perilaku.absen.data.integration";
    final String appUrl = "http://ppk-bkd.nttprov.go.id:9003";
    final String db="skp_ntt_db";
    final String login="admin";
    final String password ="bkdntt#123";

    // project_perilaku_absen_data_integration
    public void insert(List data) throws XmlRpcException, MalformedURLException {
        final XmlRpcClient models = new XmlRpcClient() {{
            setConfig(new XmlRpcClientConfigImpl() {{
                setServerURL(new URL(String.format("%s/xmlrpc/2/object", appUrl)));
            }});
        }};

        int uid = login(appUrl,db,login,password);
        final Integer id = (Integer)models.execute("execute_kw", asList(
                db, uid, password,
                tableName, "create",
                data
        ));



    }

    public List<UserSKPDTO> getEmployee()  throws XmlRpcException, MalformedURLException{
        final XmlRpcClient models = new XmlRpcClient() {{
            setConfig(new XmlRpcClientConfigImpl() {{
                setServerURL(new URL(String.format("%s/xmlrpc/2/object", appUrl)));
            }});
        }};
        int uid = login(appUrl,db,login,password);
        List<Object> list = asList((Object[])models.execute("execute_kw", asList(
                db, uid, password,
                "res.partner", "search_read",
                asList(asList(
                       // asList("nip", "!=", null),
                        asList("employee", "=", true))),
                new HashMap() {{
                    put("fields", asList("name", "nip"));
                  //  put("limit", 10);
                }}
        )));
        return convertToUserSKP(list);
    }

    private List<UserSKPDTO> convertToUserSKP(List<Object> list){
        List<UserSKPDTO> users = new ArrayList<>();
        for(Object o:list){
            if(o instanceof  HashMap){
                HashMap m = (HashMap) o;
                if(m.get("nip") instanceof String){
                    UserSKPDTO user = new UserSKPDTO(
                        (String) m.get("nip"),
                        (String) m.get("name"));
                    users.add(user);
                }
            }
        }
        return users;
    }

    public int login(String url, String db, String login, String password) throws XmlRpcException, MalformedURLException {
        XmlRpcClient client = new XmlRpcClient();
        XmlRpcClientConfigImpl config = new XmlRpcClientConfigImpl();
        config.setEnabledForExtensions(true);
        //config.setServerURL(new URL(url+"/xmlrpc/common"));
        config.setServerURL(new URL(url+"/xmlrpc/2/common"));
        client.setConfig(config);
        //Connect
        //Object[] empty = null; // Ok
        //Object[] params = new Object[] {db,login,password, empty}; // Ok
        Object[] params = new Object[] {db,login,password}; // Ok & simple
        Object uid = client.execute("login", params);

        if (uid instanceof Integer)
            return (int) uid;
        return -1;
    }

}
