import React, { useState } from "react";
import API from "../services/api";
import { capitalizeWords, findDuplicates } from "../utils/helpers";

const ResumeForm = ({ setData, setResumeId }) => {
  const [form, setForm] = useState({
    full_name: "",
    email: "",
    phone: "",
    professional_summary: "",
    skills: [],
  });

  const [skillInput, setSkillInput] = useState("");
  const [warning, setWarning] = useState("");

  // 🔹 Handle input change
  const handleChange = (e) => {
    const updated = {
      ...form,
      [e.target.name]: e.target.value,
    };

    setForm(updated);
    setData(updated); // live preview
  };

  // 🔹 Add Skill
  const addSkill = () => {
    const skill = capitalizeWords(skillInput.trim());
    if (!skill) return;

    const newSkills = [...form.skills, skill];

    const duplicates = findDuplicates(newSkills);
    if (duplicates.length > 0) {
      setWarning(`Duplicate skill detected: ${duplicates[0]}`);
      return;
    }

    const updated = { ...form, skills: newSkills };

    setForm(updated);
    setData(updated);
    setSkillInput("");
    setWarning("");
  };

  // 🔹 Submit (FIXED FOR BACKEND)
  const handleSubmit = async (e) => {
    e.preventDefault();

    const payload = {
      full_name: form.full_name,
      email: form.email,
      phone: form.phone,
      professional_summary: form.professional_summary,
      skills: form.skills.map((s) => ({
        skill_name: s,
      })),
    };

    try {
      const res = await API.post("resumes/create/", payload);

      console.log("SUCCESS:", res.data);

      setResumeId(res.data.resume_id);

      alert("Resume Created ✅");
    } catch (err) {
      console.log("ERROR:", err.response?.data);
      alert("Error creating resume");
    }
  };

  return (
    <div style={{ width: "40%" }}>
      <h2>Resume Builder</h2>

      <input
        placeholder="Full Name"
        onChange={(e) =>
          handleChange({
            target: {
              name: "full_name",
              value: capitalizeWords(e.target.value),
            },
          })
        }
      />

      <input
        name="email"
        placeholder="Email"
        onChange={handleChange}
      />

      <input
        name="phone"
        placeholder="Phone"
        onChange={handleChange}
      />

      {/* Skills */}
      <div>
        <input
          placeholder="Add Skill"
          value={skillInput}
          onChange={(e) => setSkillInput(e.target.value)}
        />
        <button onClick={addSkill}>Add</button>

        {warning && <p style={{ color: "red" }}>{warning}</p>}

        <ul>
          {form.skills.map((s, i) => (
            <li key={i}>{s}</li>
          ))}
        </ul>
      </div>

      {/* Summary */}
      <textarea
        name="professional_summary"
        placeholder="Professional Summary"
        onChange={handleChange}
      />

      <button onClick={handleSubmit}>Save Resume</button>
    </div>
  );
};

export default ResumeForm;