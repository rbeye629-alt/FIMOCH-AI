 const chatForm = document.getElementById("chatForm");

if (chatForm) {
    chatForm.addEventListener("submit", async function(event) {
        event.preventDefault();

        const input = document.getElementById("messageInput");
        const chatBox = document.getElementById("chatBox");
        const message = input.value.trim();

        if (message === "") return;

        const userMessage = document.createElement("div");
        userMessage.className = "message user";
        userMessage.textContent = message;
        chatBox.appendChild(userMessage);

        input.value = "";

        try {
            const response = await fetch("/chat", {
                method: "POST",
                headers: {
                    "Content-Type": "application/json"
                },
                body: JSON.stringify({message: message})
            });

            const data = await response.json();

            const botMessage = document.createElement("div");
            botMessage.className = "message bot";
            botMessage.textContent = data.reponse;
            chatBox.appendChild(botMessage);

        } catch (error) {
            console.error(error);
        }
    });
}