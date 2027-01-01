import axios from "axios";

const api =axios.create({baseURL:"http://localhost:8080"})

export const healthCheck=()=>{
    return api.get("/api/v1/health/");
}
export const upload=(file)=>{
    return api.post("api/v1/openApi/upload",file, {
        headers:{
            "Content-Type":"multipart/form-data"
        }
    })
}

export const getSummary=(id)=>{
    return api.get(`api/v1/openApi/summary/${id}`);
}