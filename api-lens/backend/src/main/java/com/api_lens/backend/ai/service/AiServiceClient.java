package com.api_lens.backend.ai.service;

import com.api_lens.backend.openApi.dto.EndpointDto;
import com.api_lens.backend.openApi.dto.GenerateRequest;
import com.api_lens.backend.openApi.dto.GenerationOptions;
import com.api_lens.backend.openApi.dto.OperationFact;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.core.ParameterizedTypeReference;
import org.springframework.http.MediaType;
import org.springframework.http.client.JdkClientHttpRequestFactory;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestClient;

import java.net.http.HttpClient;
import java.util.Map;
import java.util.UUID;

@Service
public class AiServiceClient {
    private final RestClient restClient;

    HttpClient http= HttpClient.newBuilder().version(HttpClient.Version.HTTP_1_1).build();


    public AiServiceClient(RestClient.Builder builder,
                           @Value("${AI.SERVICE.BASE_URL}") String baseUrl) {

        this.restClient = builder.baseUrl(baseUrl).requestFactory(new JdkClientHttpRequestFactory(http)).build();
    }
    public Map<String,String> health(){
        return restClient.get()
                .uri("/internal/v1/health")
                .retrieve()
                .body(new ParameterizedTypeReference<Map<String, String>>() {});
    }

    public String resAiService(EndpointDto endpointDto){
        GenerateRequest request=new GenerateRequest(
                "1",
                UUID.randomUUID().toString(),
                new OperationFact(endpointDto.getHttpMethod(),endpointDto.getPath(),endpointDto.getSummary(),
                        endpointDto.getParameters(),endpointDto.getResponse()),
                new GenerationOptions("detailed for a developer new to this API",4000)
        );
        System.out.println(endpointDto);
        System.out.println(request);
        return restClient.post().uri("/internal/v1/generate").contentType(MediaType.APPLICATION_JSON).
                body(request).retrieve().requiredBody(String.class);
    }


}
