export const analyzeText = (text = "") => {
    const words = text.trim() ? text.trim().split(/\s+/).length : 0;
    const characters = text.length;
    const paragraphs = text.split("\n").filter(p => p.trim() !== "").length;
    const readingTime = Math.ceil(words / 200);
  
    return { words, characters, paragraphs, readingTime };
  };