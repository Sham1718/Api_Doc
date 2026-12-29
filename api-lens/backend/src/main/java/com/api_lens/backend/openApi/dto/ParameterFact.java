package com.api_lens.backend.openApi.dto;

import com.fasterxml.jackson.annotation.JsonProperty;

public record ParameterFact(String name, @JsonProperty ("in") String location,boolean required , String sourcePointer) {
}
