package com.api_lens.backend.openApi.service;

import com.api_lens.backend.ai.service.AiServiceClient;
import com.api_lens.backend.openApi.dto.*;
import com.api_lens.backend.openApi.store.OpenApiStore;
import com.api_lens.backend.openApi.store.PathStore;
import io.swagger.parser.OpenAPIParser;
import io.swagger.v3.oas.models.OpenAPI;
import io.swagger.v3.oas.models.Operation;
import io.swagger.v3.oas.models.PathItem;
import io.swagger.v3.oas.models.Paths;
import io.swagger.v3.parser.core.models.SwaggerParseResult;
import org.jspecify.annotations.Nullable;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.multipart.MultipartFile;

import java.io.IOException;
import java.nio.charset.StandardCharsets;
import java.time.Instant;
import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;

@Service
public class SpecificationService {
    private final OpenApiStore store;
    private final PathStore pathStore;
    private final AiServiceClient serviceClient;

    public SpecificationService(OpenApiStore store, PathStore pathStore, AiServiceClient serviceClient) {
        this.store = store;
        this.pathStore = pathStore;
        this.serviceClient = serviceClient;
    }


    public SpecificationSummaryDto uploadDoc(MultipartFile file) throws IOException {
        String content=new String(file.getBytes(), StandardCharsets.UTF_8);
        SwaggerParseResult result=new OpenAPIParser().readContents(content,null,null);
        List<String>message=result.getMessages()==null?List.of():result.getMessages();
        SpecFormat format=content.stripLeading().startsWith("{")?SpecFormat.JSON:SpecFormat.YAML;
        OpenAPI api=result.getOpenAPI();
        SpecificationDto dto;
        List<EndpointDto> endpointDto=getEndpoints(api);

        if(api==null){
            dto=new SpecificationDto(UUID.randomUUID().toString(),file.getOriginalFilename(), file.getSize(), format,content,
                    SpecStatus.Invalid,null,null,null,0,
                    0,0,message, Instant.now());
        } else {
            int path=api.getPaths()==null ? 0 : api.getPaths().size();
            int ops=api.getPaths() == null ? 0 : api.getPaths().values().stream()
                    .mapToInt(p-> p.readOperations().size()).sum();
            int schemas=(api.getComponents() == null || api.getComponents().getSchemas()==null) ? 0:
                    api.getComponents().getSchemas().size();
            dto =new SpecificationDto(UUID.randomUUID().toString(), file.getOriginalFilename(), file.getSize(), format,content,
                    SpecStatus.Parse,api.getOpenapi(),api.getInfo()!=null ?api.getInfo().getTitle() :null,
                    api.getInfo()!=null ? api.getInfo().getVersion() : null,path,ops,schemas,message,Instant.now() );

        }
        return store.storeDoc(dto,endpointDto);

    }

    private List<EndpointDto> getEndpoints(OpenAPI api){
        Paths paths=api.getPaths();
        List<EndpointDto> endpoints=new ArrayList<>();



        if(paths!=null){
            for(Map.Entry<String , PathItem> pathItemEntry: paths.entrySet()){
                String path=pathItemEntry.getKey();
                PathItem pathItem=pathItemEntry.getValue();


                Map<PathItem.HttpMethod,Operation> operationMap =pathItem.readOperationsMap();
                for (Map.Entry<PathItem.HttpMethod, Operation> operationEntry : operationMap.entrySet()){
                    String method=operationEntry.getKey().name();
                    Operation operation=operationEntry.getValue();

                    EndpointDto dto=new EndpointDto();
                    dto.setPath(path);
                    dto.setHttpMethod(method);
                    dto.setOperationId(operation.getOperationId());
                    dto.setSummary(operation.getSummary());
                    String base="#/paths"+path.replace("~","~0").replace("/","~1")+"/"
                            +method.toLowerCase();
                    List<ParameterFact> parameterFacts=new ArrayList<>();
                    if (operation.getParameters()!=null){
                        for (int i = 0; i < operation.getParameters().size(); i++) {
                            Map<String,Object>schema=new ConcurrentHashMap<>();

                            var p=operation.getParameters().get(i);
                            var s=p.getSchema();
                            if (s!=null){
                                if (s.getType()!=null)schema.put("Type",s.getType());
                                if (s.getDefault()!=null)schema.put("Default",s.getDefault());
                                if (s.getFormat()!=null)schema.put("Format",s.getFormat());
                                if (s.getMaximum()!=null)schema.put("Maximum",s.getMaximum());
                            }
                            parameterFacts.add(new ParameterFact(p.getName(),p.getIn()
                                    ,Boolean.TRUE.equals(p.getRequired()),schema,p.getDescription(),base+"/parametwer/"+i));

                        }
                    }
                    List<ResponseFact> response=new ArrayList<>();
                    if (operation.getResponses()!=null){
                        operation.getResponses().forEach((code,r)->response.
                                add(new ResponseFact(code,r.getDescription(),base+"/responses/"+code)));
                    }
                    dto.setParameters(parameterFacts);
                    dto.setResponse(response);
                    endpoints.add(dto);
                }
            };
        }
        return pathStore.storeEndPoint(endpoints);
    }

    public EndpointDto getEndpoint(String id) {
        return pathStore.getEndPoint(id);
    }

    public @Nullable String getSummary(String id) {
        return serviceClient.resAiService(getEndpoint(id));
    }
    //specification/: version policy, Swagger Parser adapter, parse result, diagnostics.
    //export/: Markdown renderer and download response.
    //session/: in-memory bounded session store, TTL and expiry.
    //quality/: deterministic checks and warning model.
}
