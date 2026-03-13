import React, {useEffect, useState} from "react";
import {fetchRepoMetrics} from "./api";

function RepoAnalysis(){

  const [metrics,setMetrics] = useState({});

  useEffect(()=>{
    fetchRepoMetrics().then(res=>{
      setMetrics(res.data);
    }).catch(()=>{});
  },[]);

  return(
    <div>
      <h2>Repository Metrics</h2>

      <p>Average Score: {metrics.average_score}</p>
      <p>Total Issues: {metrics.total_issues}</p>
      <p>Security Issues: {metrics.security_issues}</p>

    </div>
  );
}

export default RepoAnalysis;