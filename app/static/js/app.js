document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll("form").forEach(form => {
    form.addEventListener("submit", e => {
      const start = form.querySelector("input[name='start_time']");
      const end = form.querySelector("input[name='end_time']");

      if (start && end && start.value && end.value) {
        if (new Date(start.value) >= new Date(end.value)) {
          e.preventDefault();
          alert("End time must be after start time");
        }
      }
    });
  });
});
