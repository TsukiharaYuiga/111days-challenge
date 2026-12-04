const cards = [
    { question: "Webページで一番大きな見出しを作るタグは何ですか？", answer: "<h1> タグ" },
    { question: "別のページへ移動するリンクを作るタグは何ですか？", answer: "<a> タグ" },
    { question: "文字の色を変更するプロパティは何ですか？", answer: "color" },
    { question: "要素の外側の余白（マージン）を指定するプロパティは何ですか？", answer: "margin" },
    { question: "ブラウザの画面にポップアップでメッセージを表示する関数は何ですか？", answer: "alert()" },
];

let currentIndex = 0;
let isShowingAnswer = false;

const cardNumber = document.querySelector("#card-number");
const questionSentence = document.querySelector("#question");
const answerBtn = document.querySelector("#answer-btn");
const nextBtn = document.querySelector("#next-btn");

const renderCard = () => {
    const currentCard = cards[currentIndex];

    cardNumber.textContent = `${currentIndex + 1} / ${cards.length}`;

    if (isShowingAnswer) {
        questionSentence.textContent = currentCard.answer;
        questionSentence.classList.add("answer");
        answerBtn.textContent = "問題に戻る";
    } else {
        questionSentence.textContent = currentCard.question;
        questionSentence.classList.remove("answer");
        answerBtn.textContent = "答えを見る";
    }
}

answerBtn.addEventListener("click", () => {
    isShowingAnswer = !isShowingAnswer;
    renderCard();
});

nextBtn.addEventListener("click", () => {
    currentIndex = (currentIndex + 1) % cards.length;
    isShowingAnswer = false;
    renderCard();
});

renderCard();