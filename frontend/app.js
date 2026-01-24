const form = document.getElementById("planner-form");
const result = document.getElementById("result");

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  result.innerHTML = "⏳ Generating plan...";

  const syllabus = document
    .getElementById("syllabus")
    .value
    .split("\n")
    .map(s => s.trim())
    .filter(Boolean);

  const payload = {
    subject: document.getElementById("subject").value,
    syllabus: syllabus,
    exam_date: document.getElementById("exam_date").value,
    daily_study_hours: Number(document.getElementById("hours").value)
  };

  try {
    const res = await fetch("http://127.0.0.1:8000/planner", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload)
    });

    const data = await res.json();

    if (!res.ok) {
      result.innerHTML = `❌ ${data.detail}`;
      return;
    }

    renderPlan(data);

  } catch (err) {
    result.innerHTML = "❌ Server not reachable";
  }
});

function renderPlan(plan) {
  result.innerHTML = `<h2>${plan.subject}</h2>`;

  plan.dailyPlan.forEach(day => {
    const card = document.createElement("div");
    card.className = "card";

    card.innerHTML = `
      <h3>Day ${day.day} (${day.hours} hrs)</h3>
      <ul>
        ${day.topics.map(t => `<li>${t}</li>`).join("")}
      </ul>
    `;

    result.appendChild(card);
  });
}
