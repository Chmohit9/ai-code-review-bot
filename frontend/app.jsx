import React from "react";
import Dashboard from "./Dashboard";
import RepoAnalysis from "./RepoAnalysis";

function App() {
  return (
    <div style={{padding:"20px"}}>
      <h1>AI Code Review Dashboard</h1>
      <Dashboard />
      <RepoAnalysis />
    </div>
  );
}

export default App;