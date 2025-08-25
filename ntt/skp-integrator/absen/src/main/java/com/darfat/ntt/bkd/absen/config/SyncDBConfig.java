package com.darfat.ntt.bkd.absen.config;

import javax.persistence.EntityManagerFactory;
import javax.sql.DataSource;

import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.boot.context.properties.ConfigurationProperties;
import org.springframework.boot.jdbc.DataSourceBuilder;
import org.springframework.boot.orm.jpa.EntityManagerFactoryBuilder;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;
import org.springframework.data.jpa.repository.config.EnableJpaRepositories;
import org.springframework.orm.jpa.JpaTransactionManager;
import org.springframework.orm.jpa.JpaVendorAdapter;
import org.springframework.orm.jpa.LocalContainerEntityManagerFactoryBean;
import org.springframework.orm.jpa.vendor.HibernateJpaVendorAdapter;
import org.springframework.transaction.PlatformTransactionManager;
import org.springframework.transaction.annotation.EnableTransactionManagement;

import java.util.Properties;

@Configuration
@EnableTransactionManagement
@EnableJpaRepositories(entityManagerFactoryRef = "syncEntityManagerFactory",
        transactionManagerRef = "syncTransactionManager", basePackages = {"com.darfat.ntt.bkd.absen.sync.repository"})
public class SyncDBConfig {

    @Bean(name = "syncDataSource")
    @ConfigurationProperties(prefix = "sync.datasource")
    public DataSource syncDataSource() {
        return DataSourceBuilder.create().build();
    }

    @Bean(name = "syncEntityManagerFactory")
    public LocalContainerEntityManagerFactoryBean syncEntityManagerFactory(
            EntityManagerFactoryBuilder builder, @Qualifier("syncDataSource") DataSource dataSource) {
//        LocalContainerEntityManagerFactoryBean em = new LocalContainerEntityManagerFactoryBean();
//        em.setDataSource(dataSource);
//        em.setPackagesToScan("com.darfat.ntt.bkd.absen.sync.entity");
//
//        JpaVendorAdapter vendorAdapter = new HibernateJpaVendorAdapter();
//        em.setJpaVendorAdapter(vendorAdapter);
//
//        Properties properties = new Properties();
//        properties.setProperty("show-sql", "true");
//        properties.setProperty("hibernate.cache.use_second_level_cache", "false");
//        properties.setProperty("hibernate.cache.use_query_cache", "false");
//        properties.setProperty("hibernate.generate_statistics", "false");
//        //properties.setProperty("hibernate.id.new_generator_mappings","false");
//
//        em.setJpaProperties(properties);
            return builder.dataSource(dataSource).packages("com.darfat.ntt.bkd.absen.sync.entity").persistenceUnit("sync")
                    .build();
        //return em;
    }

    @Bean(name = "syncTransactionManager")
    public PlatformTransactionManager syncTransactionManager(
            @Qualifier("syncEntityManagerFactory") EntityManagerFactory syncEntityManagerFactory) {
        return new JpaTransactionManager(syncEntityManagerFactory);
    }
}
