async function sendMessage() {
    let input = document.getElementById("input");
    let message = input.value;

    if (!message) return;

    document.getElementById("messages").innerHTML +=
        `<p><b>You:</b> ${message}</p>`;

    let res = await fetch("http://127.0.0.1:8000/chat", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({message})
    });

    let data = await res.json();

    document.getElementById("messages").innerHTML +=
        `<p><b>Bot:</b> ${data.reply}</p>`;

    data.products.forEach(p => {
        document.getElementById("messages").innerHTML +=
`<p>${p.name} - Rs. ${p.price}</p>`;
    });

    input.value = "";
}