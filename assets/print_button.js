// Observer pattern to see if print button has been loaded. If loaded in, attatch ctrl + p action to it

document.addEventListener('DOMContentLoaded', function () {

    function attachPrintHandler() {

        const printButton = document.getElementById('print_button');

        // !printButton.dataset.listernerAttached checks if there's already an event attatched to the button so it won't happen again upon page reload
        if (printButton && !printButton.dataset.listenerAttached) {

            printButton.addEventListener('click', function () {
                window.print();
                printButton.blur();
            });

            printButton.dataset.listenerAttached = "true"; // Avoid multiple listeners
        }
    }

    // Try immediately in case the element is already there
    attachPrintHandler();

    // Observe DOM changes and re-try
    const observer = new MutationObserver(function () {

        attachPrintHandler();

    });

    observer.observe(document.body, { childList: true, subtree: true });
});
