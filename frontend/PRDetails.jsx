import React, {useEffect, useState} from "react";
import {fetchPRReport} from "./api";

function PRDetails({pr}){

  const [data,setData] = useState(null);

  useEffect(()=>{
    fetchPRReport(pr).then(res=>{
      setData(res.data);
    }).catch(()=>{});
  },[pr]);

  if(!data) return <div>Loading...</div>;

  return(
    <div>

      <h2>PR #{pr}</h2>

      <h3>Score: {data.score}</h3>

      <h4>Issues</h4>
      <ul>
        {data.issues.map((i,index)=>(
          <li key={index}>{i}</li>
        ))}
      </ul>

    </div>
  );
}

export default PRDetails;