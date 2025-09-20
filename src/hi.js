location.replace("https://www.geeksforgeeks.org/javascript/how-to-scroll-to-bottom-of-div-in-javascript/");

window.alert("hih");

let ScrollDiv = document.getElementById('scrollableDiv');

function ScrollToBottom(){
    ScrollDiv.scrollTop = ScrollDiv.scrollHeight;
}

ScrollToBottom();