chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
    if (request.action === "SOLVE_BOARD") {
        fetch("http://localhost:5000/solve", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({
                board: request.rocks,
                hand: request.hand_cards,
                mode: request.mode
            })
        })
        .then(res => res.json())
        .then(data => sendResponse({ solution: data.solution }))
        .catch(err => console.error("Python server error:", err));

        return true;
    }
});
