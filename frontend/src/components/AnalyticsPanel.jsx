import React from "react";
import { analyzeText } from "../utils/analytics";

const AnalyticsPanel = ({ text }) => {
  const { words, characters, paragraphs, readingTime } = analyzeText(text);

  return (
    <div>
      <h4>Analytics</h4>
      <p>Words: {words}</p>
      <p>Characters: {characters}</p>
      <p>Paragraphs: {paragraphs}</p>
      <p>Reading Time: {readingTime} min</p>

      {words > 700 && (
        <p style={{ color: "red" }}>
          Resume length should be under 700 words
        </p>
      )}
    </div>
  );
};

export default AnalyticsPanel;