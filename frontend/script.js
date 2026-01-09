const askBtn = document.getElementById("askBtn");
const questionInput = document.getElementById("question");
const answerP = document.getElementById("answer");

askBtn.addEventListener("click", async () => {
  const question = questionInput.value.trim();

  if (!question) {
    alert("Please type a question!");
    return;
  }

  try {
    const response = await fetch("http://127.0.0.1:8000/ask", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ question })
    });

    const data = await response.json();
    answerP.innerText = data.answer;

  } catch (err) {
    console.error(err);
    answerP.innerText = "Error: Could not get answer from backend.";
  }
});
