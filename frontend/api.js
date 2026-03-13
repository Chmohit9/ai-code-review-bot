import axios from "axios";

const API = axios.create({
  baseURL: "http://localhost:8000"
});

export const fetchReports = () => API.get("/api/reports");

export const fetchPRReport = (pr) => API.get(`/api/reports/${pr}`);

export const fetchRepoMetrics = () => API.get("/api/repository/metrics");