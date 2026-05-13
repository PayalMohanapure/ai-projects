document
    .getElementById("todo-form")
    .addEventListener("submit", function (event) {
        event.preventDefault();

        const input = document.getElementById("todo-input");
        const newTask = input.value.trim();

        if (newTask) {
            const list = document.getElementById("todo-list");
            const listItem = document.createElement("li");

            listItem.textContent = newTask;
            list.appendChild(listItem);

            input.value = "";
        }
    });
