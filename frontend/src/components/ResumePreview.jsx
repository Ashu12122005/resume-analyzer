import React, { useState } from "react";
import API from "../services/api";
import AnalyticsPanel from "./AnalyticsPanel";

const ResumePreview = ({ data, resumeId }) => {
  const [email, setEmail] = useState("");

  if (!data) return <div style={{ width: "60%" }}>No Preview</div>;

  const downloadPDF = async () => {
    if (!resumeId) {
      alert("Please create resume first");
      return;
    }

    try {
      await API.get(`pdf/generate/${resumeId}/`);
      const protect = await API.get(`pdf/protect/${resumeId}/`);

      const res = await API.get(`pdf/download/${resumeId}/`, {
        responseType: "blob",
      });

      const url = window.URL.createObjectURL(new Blob([res.data]));
      window.open(url);

      alert("Password: " + (protect.data?.password || ""));
    } catch (err) {
      console.error(err);
      alert("PDF Error");
    }
  };

  const sendEmail = async () => {
    if (!resumeId) {
      alert("Please create resume first");
      return;
    }

    try {
      await API.post("share/email/", {
        resume_id: resumeId,
        email,
      });

      alert("Email Sent ✅");
    } catch (err) {
      console.error(err);
      alert("Email Failed ❌");
    }
  };

  return (
    <div style={{ width: "60%", border: "1px solid black", padding: "10px" }}>
      <h2>{data.full_name}</h2>
      <p>{data.email}</p>
      <p>{data.phone}</p>

      <h3>Skills</h3>
      <ul>
        {data.skills.map((s, i) => (
          <li key={i}>{s}</li>
        ))}
      </ul>

      <h3>Summary</h3>
      <p>{data.professional_summary}</p>

      <AnalyticsPanel text={data.professional_summary} />

      <hr />

      <button onClick={downloadPDF}>Download PDF</button>

      <div>
        <input
          placeholder="Enter Email"
          onChange={(e) => setEmail(e.target.value)}
        />
        <button onClick={sendEmail}>Send Email</button>
      </div>
    </div>
  );
};

export default ResumePreview;