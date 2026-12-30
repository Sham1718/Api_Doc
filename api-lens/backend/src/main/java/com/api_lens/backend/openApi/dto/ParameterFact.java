package com.api_lens.backend.openApi.dto;

import com.fasterxml.jackson.annotation.JsonProperty;

import java.util.Map;

public record ParameterFact(String name,
                            @JsonProperty ("in") String location,
                            boolean required ,
                            Map<String, Object>schema,
                            String description,
                            String sourcePointer) {
}
