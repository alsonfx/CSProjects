if (!localStorage.getItem('counter')) {
    localStorage.setItem('counter', 0);
}

// defines the function count
function count() {
    let counter = localStorage.getItem('counter');
    counter++;
    document.querySelector("h1").innerHTML = counter;
    localStorage.setItem('counter', counter);

    /*
    if (counter % 10 === 0) {
        alert(`Count is now ${counter}`);
    }*/
}

// After page is loaded, runs count function when button is clicked.
document.addEventListener("DOMContentLoaded", () => {
    document.querySelector('h1').innerHTML = localStorage.getItem('counter');
    document.querySelector('button').onclick = count;

    // setInterval(count, 1000);
});