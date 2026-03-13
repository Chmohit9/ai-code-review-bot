import React, {useEffect, useState} from "react";
import {fetchReports} from "./api";

function Dashboard() {

  const [reports,setReports] = useState([]);

  useEffect(()=>{
    fetchReports().then(res=>{
      setReports(res.data);
    }).catch(()=>{});
  },[]);

  return (
    <div>
      <h2>Recent Pull Request Reviews</h2>

      <ul>
        {reports.map((r,i)=>(
          <li key={i}>
            PR #{r.pr} - Score: {r.score}
          </li>
        ))}
      </ul>

    </div>
  );
}

export default Dashboard;