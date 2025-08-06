// JavaScript for Dynamic Functionality

// Form Validation Example
document.addEventListener("DOMContentLoaded", function () {
    const form = document.querySelector("#employee-form");
    const nameInput = document.querySelector("#name");
    const salaryInput = document.querySelector("#salary");
    const departmentInput = document.querySelector("#department");

    form.addEventListener("submit", function (event) {
        let valid = true;

        // Clear previous error messages
        document.querySelectorAll(".error-message").forEach(function (element) {
            element.remove();
        });

        // Validate Name
        if (!nameInput.value.trim()) {
            valid = false;
            const error = createErrorMessage("Name is required.");
            nameInput.parentElement.appendChild(error);
        }

        // Validate Salary
        if (!salaryInput.value.trim() || isNaN(salaryInput.value)) {
            valid = false;
            const error = createErrorMessage("Valid salary is required.");
            salaryInput.parentElement.appendChild(error);
        }

        // Validate Department
        if (!departmentInput.value.trim()) {
            valid = false;
            const error = createErrorMessage("Department is required.");
            departmentInput.parentElement.appendChild(error);
        }

        if (!valid) {
            event.preventDefault(); // Stop form submission if invalid
        }
    });

    // Helper function to create error message
    function createErrorMessage(message) {
        const div = document.createElement("div");
        div.classList.add("error-message");
        div.style.color = "red";
        div.style.marginTop = "5px";
        div.textContent = message;
        return div;
    }
});
