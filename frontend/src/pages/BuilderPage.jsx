import React, { useState } from "react";
import ResumeForm from "../components/ResumeForm";
import ResumePreview from "../components/ResumePreview";

const BuilderPage = () => {
  const [data, setData] = useState(null);
  const [resumeId, setResumeId] = useState(null);

  return (
    <div style={{ display: "flex", gap: "20px", padding: "20px" }}>
      
      {/* LEFT → FORM */}
      <ResumeForm setData={setData} setResumeId={setResumeId} />

      {/* RIGHT → PREVIEW */}
      <ResumePreview data={data} resumeId={resumeId} />

    </div>
  );
};

export default BuilderPage;