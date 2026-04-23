import React, { useEffect, useState } from "react";
import { getDashboard } from "../api";

export default function Dashboard() {
  const [data, setData] = useState(null);

  useEffect(() => {
    getDashboard().then(res => setData(res.data));
  }, []);

  if (!data) return <div>Loading...</div>;

  return (
    <div>
      <h2>Dashboard</h2>
      <p>Total Products: {data.total_products}</p>
      <p>Total Reviews: {data.total_reviews}</p>
      <p>Avg Rating: {data.avg_rating}</p>
      <p>Revenue: ₹{data.estimated_revenue}</p>
    </div>
  );
}