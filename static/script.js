async function sendMessage() {
  const message = document.getElementById("message").value;

  const response = await fetch("/chat", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      message: message,
    }),
  });

  const data = await response.json();

  const chatBox = document.getElementById("chat-box");

  chatBox.innerHTML += `
        <p><strong>Você:</strong> ${message}</p>
        <p><strong>Agente:</strong> ${data.response}</p>
    `;
}
