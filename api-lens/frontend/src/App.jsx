import { useEffect, useState } from 'react'
import './App.css'
import { healthCheck,upload,getSummary } from './service/OpenApiService'

function App() {

  const[health,setHealth]=useState("");
  const[file,setFile]=useState();
  const[result,setResult]=useState("");
  const[endpoints,setEndpoints]=useState([]);
  const [id,setId]=useState("0");
  const[summary,setSummary]=useState("");

  const HealthCheck=async()=>{
    try {
      const res =await healthCheck();
      // console.log(res);
      setHealth(res.data.Status);
    } catch (error) {
      console.log(error);
    }
  }
  // console.log(health)

  const HandleUpload=async()=>{
    try{
      console.log(file);
      const form =new FormData();
      form.append("file",file)
      const res=await upload(form);
      const data=res.data;
      setResult(data);
     setEndpoints(Array.isArray(data?.endpointDtoList) ? data.endpointDtoList : []);
     setId(data.endpointDtoList[0].id)
    }catch(error){
      console.log(error);
    }
  }
  console.log(id);
  

  

  const getSummaryBy=async()=>{
    try {
      const res= await getSummary(id);
      setSummary(res.data);
      console.log(res.data);
    } catch (error) {
      console.log(error);
    }
  }

  useEffect(()=>{
    HealthCheck();
  },[]
  )
  
  // const endpoints=result.endpointDtoList;
  // console.log(endpoints);
  

  return (
    <>
  <h1 className=' bg-red-700 text-2xl font-bold'>shyam</h1>
    <div className='text-2xl text-orange-300 font-bold'>{health}</div>
    <div>
    <input type="file" name="" id="" onChange={(e)=> setFile(e.target.files[0])} />
    <button onClick={()=>HandleUpload()}>Submit</button>
    </div>
    <div>
     {endpoints.length === 0 ? (
      <p>No endpoints found.</p>
    ) : (
      <ul className="space-y-2 mt-2">
        {endpoints.map((ep, idx) => (
          <li key={ep.id ?? `${ep.method}-${ep.path}-${idx}`} className="border p-2 rounded">
            {/* {console.log(endpoints[0].id)} */}
            <span className="font-mono font-bold">{ep.method}</span>{" "}
            <span className="font-mono">{ep.path}</span>
            {ep.summary && <p className="text-sm text-gray-600">{ep.summary}</p>}
            <button onClick={()=>getSummaryBy()}>get summary </button>
          </li>
        ))}
      </ul>
    )}
    </div>
    </>
 
  )
}

export default App
