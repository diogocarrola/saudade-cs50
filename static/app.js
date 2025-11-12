const form = document.getElementById("form");
const input = document.getElementById("input");
const chat = document.getElementById("chat");
const sendBtn = document.getElementById("send-btn");

function append(kind, text) {
  const el = document.createElement("div");
  el.className = "msg " + kind;
  el.textContent = text;
  chat.appendChild(el);
  chat.scrollTop = chat.scrollHeight;
  return el;
}

form.addEventListener("submit", async (e) => {
  e.preventDefault();
  const text = input.value.trim();
  
  if (!text) return;
  
  // Disable input while sending
  input.disabled = true;
  sendBtn.disabled = true;
  
  // Show user message
  append("user", text);
  input.value = "";
  
  // Show typing indicator
  const typingEl = append("typing", "Saudade is thinking");
  
  try {
    const res = await fetch("/api/chat", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ message: text }),
    });
    
    const data = await res.json();
    
    // Remove typing indicator
    typingEl.remove();
    
    if (data.reply) {
      append("bot", data.reply);
    } else if (data.error) {
      append("bot", "I didn't catch that. Could you say it again?");
    } else {
      append("bot", "Something went wrong. Please try again.");
    }
  } catch (err) {
    console.error("Error:", err);
    typingEl.remove();
    append("bot", "Sorry, I'm having trouble connecting. Please try again.");
  } finally {
    // Re-enable input
    input.disabled = false;
    sendBtn.disabled = false;
    input.focus();
  }
});

// Focus input on page load
input.focus();

// Allow Enter to submit (Shift+Enter for newline if needed later)
input.addEventListener("keypress", (e) => {
  if (e.key === "Enter" && !e.shiftKey) {
    form.dispatchEvent(new Event("submit"));
  }
});