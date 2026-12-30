package com.api_lens.backend.openApi.dto;

import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;


@Data
@AllArgsConstructor
@NoArgsConstructor
public class GenerateRequest {
    private String contractVersion;
    private String requestId;
    private OperationFact operation;
    private GenerationOptions options;
}
