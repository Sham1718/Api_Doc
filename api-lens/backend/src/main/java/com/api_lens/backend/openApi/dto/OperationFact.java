package com.api_lens.backend.openApi.dto;

import java.util.List;

public record OperationFact(String method, String path , String summary, List<ParameterFact> parameters,
                            List<ResponseFact> responses) {
}
