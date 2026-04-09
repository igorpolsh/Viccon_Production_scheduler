import { useEffect, useState } from "react";

type Job = { id: number; customer_name: string; status: string; due_date: string | null; area_m2: number | null };

export function App() {
  const [jobs, setJobs] = useState<Job[]>([]);

  useEffect(() => {
    fetch("/api/jobs")
      .then((r) => r.json())
      .then(setJobs)
      .catch(() => setJobs([]));
  }, []);

  return (
    <main style={{ fontFamily: "Inter, sans-serif", maxWidth: 960, margin: "0 auto", padding: 24 }}>
      <h1>Viccon Production Scheduler</h1>
      <p>Local-first deterministic scheduling workspace (V1 scaffold).</p>
      <section>
        <h2>Jobs</h2>
        <table width="100%" cellPadding={8} style={{ borderCollapse: "collapse" }}>
          <thead>
            <tr>
              <th align="left">ID</th>
              <th align="left">Customer</th>
              <th align="left">Status</th>
              <th align="left">Due Date</th>
              <th align="left">Area m²</th>
            </tr>
          </thead>
          <tbody>
            {jobs.map((job) => (
              <tr key={job.id}>
                <td>{job.id}</td>
                <td>{job.customer_name}</td>
                <td>{job.status}</td>
                <td>{job.due_date ?? "-"}</td>
                <td>{job.area_m2 ?? "-"}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </section>
    </main>
  );
}
