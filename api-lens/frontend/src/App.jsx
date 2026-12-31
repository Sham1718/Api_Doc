import { useEffect, useState } from 'react'
import './App.css'
import { healthCheck,upload } from './service/OpenApiService'

function App() {

  const[health,setHealth]=useState("");
  const[file,setFile]=useState();
  const[result,setResult]=useState("");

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
      setResult(res.data);
    }catch(error){
      console.log(error);
    }
  }

  useEffect(()=>{
    HealthCheck();
  },[]
  )
  

  return (
    <>
  <h1 className=' bg-red-700 text-2xl font-bold'>shyam</h1>
    <div className='text-2xl text-orange-300 font-bold'>{health}</div>
    <div>
    <input type="file" name="" id="" onChange={(e)=> setFile(e.target.files[0])} />
    <button onClick={()=>HandleUpload()}>Submit</button>
    </div>
    <div>
      {result.title}
    </div>
    </>
 
  )
}

export default App
