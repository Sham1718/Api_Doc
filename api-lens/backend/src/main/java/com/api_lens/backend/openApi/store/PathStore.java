package com.api_lens.backend.openApi.store;

import com.api_lens.backend.openApi.dto.EndpointDto;
import org.springframework.stereotype.Component;

import java.util.List;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

@Component
public class PathStore {
    ConcurrentHashMap<String, EndpointDto> endPointList=new ConcurrentHashMap<>();
    public List<EndpointDto> storeEndPoint(List<EndpointDto> endpoints){

        for (EndpointDto endpointDto:endpoints){
            do {
                endpointDto.setId(UUID.randomUUID().toString().substring(0,8));
            }while (endPointList.putIfAbsent(endpointDto.getId(),endpointDto)!=null);
        }
//        endPointList.forEach((k,v)-> System.out.println(k+v));
        return  endpoints;
    }
    public EndpointDto getEndPoint(String id){
        return endPointList.get(id);
    }

}
