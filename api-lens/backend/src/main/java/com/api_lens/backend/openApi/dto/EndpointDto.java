package com.api_lens.backend.openApi.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.util.List;

@Data
@AllArgsConstructor
@NoArgsConstructor
public class EndpointDto {
    private String id;
    private String path;
    private String httpMethod;
    private String operationId;
    private String summary;
    private List<ParameterFact> parameters;
    private List<ResponseFact> response;


}
