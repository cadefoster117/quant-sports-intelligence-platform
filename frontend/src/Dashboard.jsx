import { useState } from "react";

export default function Dashboard(){
  const [data,setData]=useState(null);

  const run=async()=>{
    const res=await fetch("http://localhost:8000/analyze?match=Arsenal vs Chelsea");
    setData(await res.json());
  }

  return (
    <div style={{padding:20}}>
      <h1>Enterprise v2 Dashboard</h1>
      <button onClick={run}>Run Analysis</button>
      {data && <pre>{JSON.stringify(data,null,2)}</pre>}
    </div>
  )
}