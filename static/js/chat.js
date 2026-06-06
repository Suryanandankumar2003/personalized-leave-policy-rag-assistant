const toggleBtn =
    document.getElementById("toggleSidebar");

const sidebar =
    document.getElementById("sidebar");

const app =
    document.querySelector(".app");

const textarea =
    document.getElementById("question-box");

const form =
    document.getElementById("chat-form");

const sendBtn =
    document.getElementById("send-btn");

const pendingMessage =
    document.getElementById("pending-message");

const pendingQuestion =
    document.getElementById("pending-question");

const messages =
    document.getElementById("messages");


// Sidebar toggle
toggleBtn.addEventListener(
    "click",
    () => {

    sidebar.classList.toggle(
        "closed"
    );

    app.classList.toggle(
        "sidebar-closed"
    );
});


// Scroll bottom
function scrollToBottom() {

    messages.scrollTo({
        top: messages.scrollHeight,
        behavior: "smooth"
    });
}


// Show loader + question
function showPendingMessage() {

    const question =
        textarea.value.trim();

    if (question === "") {
        return false;
    }

    pendingQuestion.innerText =
        question;

    pendingMessage.style.display =
        "block";

    sendBtn.disabled = true;
    sendBtn.innerText = "...";

    setTimeout(
        scrollToBottom,
        100
    );

    return true;
}


// Enter to send
textarea.addEventListener(
    "keydown",
    function(event) {

    if (
        event.key === "Enter"
        &&
        !event.shiftKey
    ) {

        event.preventDefault();

        if (
            showPendingMessage()
        ) {
            form.submit();
        }
    }
});


// Submit form
form.addEventListener(
    "submit",
    function(event) {

    if (
        !showPendingMessage()
    ) {

        event.preventDefault();
    }
});


// Auto expand textarea
textarea.addEventListener(
    "input",
    function () {

    this.style.height =
        "52px";

    this.style.height =
        this.scrollHeight +
        "px";
});


// Suggestion buttons
const suggestionButtons =
    document.querySelectorAll(
        ".suggestion-btn"
    );

suggestionButtons.forEach(
    (button) => {

    button.addEventListener(
        "click",
        () => {

        textarea.value =
            button.innerText.trim();

        textarea.dispatchEvent(
            new Event("input")
        );

        if (
            showPendingMessage()
        ) {

            form.submit();
        }
    });
});


// On load
window.onload = function () {

    pendingMessage.style.display =
        "none";

    scrollToBottom();
};