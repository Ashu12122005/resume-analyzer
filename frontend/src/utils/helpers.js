export const capitalizeWords = (text) => {
    return text
      .split(" ")
      .map(w => w.charAt(0).toUpperCase() + w.slice(1))
      .join(" ");
  };
  
  export const findDuplicates = (arr) => {
    return arr.filter((item, index) => arr.indexOf(item) !== index);
  };