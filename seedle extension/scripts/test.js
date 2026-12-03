function solveBoard() {
  const board = document.querySelector("div.board");
  const hand = document.querySelector("section.hand-dock");

  if (!board || !hand) return;

  const cells = board.getElementsByClassName("board-cell");
  const rocks = [];
  const hand_cards = [];

  for (let i = 0; i < cells.length; i++) {
    if (cells[i].classList.contains("board-cell--rock")) {
      rocks.push(i);
    }
  }

  const cards = hand.getElementsByClassName("hand-card");
  for (const card of cards) {
    const name = card.querySelector("span.hand-card__name");
    if (name) hand_cards.push(name.textContent);
  }

  const mode = window.location.pathname.includes('/night') ? "night" : "day";

  chrome.runtime.sendMessage({
    action: "SOLVE_BOARD",
    rocks: rocks,
    hand_cards: hand_cards,
    mode: mode
  }, (response) => {
    if (response && response.solution) {
      playMoves(response.solution);
    }
  });
}

window.addEventListener('load', solveBoard);

document.addEventListener('click', (event) => {
  const retryButton = event.target.closest('button.raised-control.score-action.score-action--retry');
  if (!retryButton) return;

  setTimeout(solveBoard, 100);
});

document.addEventListener('click', (event) => {
  const nextButton = event.target.closest('button.raised-control.score-action.score-action--next');
  if (!nextButton) return;

  setTimeout(solveBoard, 200);
});

function formatWords(text) {
  return text
    .split("_")
    .map(word => word.charAt(0).toUpperCase() + word.slice(1).toLowerCase())
    .join(" ");
}

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function playMoves(moves) {
  const hand = document.querySelector("section.hand-dock");
  const board = document.querySelector("div.board");
  const cells = board.getElementsByClassName("board-cell");

  for (const [index, move] of moves.entries()) {
    if (move !== "-") {
      const cards = Array.from(hand.getElementsByClassName("hand-card__name"));
      const capitalized = formatWords(move);

      const target = cards.find(el => el.textContent.trim() === capitalized);

      if (target) {
        target.click();
        await sleep(150);

        cells[index].click();
        await sleep(300);
      }
    }
  }
}

