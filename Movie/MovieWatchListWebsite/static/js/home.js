const input = document.getElementById("movieSearch");
const suggestions = document.getElementById("suggestions");

input.addEventListener("input", async function () {
  const query = input.value.trim();
  suggestions.innerHTML = "";

  if (query.length < 2) return;

  try {
    const response = await fetch(`/suggestions/?q=${encodeURIComponent(query)}`);
    const data = await response.json();

    if (data.movies.length > 0) {
      data.movies.forEach((movie) => {
        const li = document.createElement("li");
        li.className =
          "list-group-item list-group-item-action bg-dark text-white border-secondary d-flex align-items-center";
        li.innerHTML = `
          <img src="${movie.poster || "https://via.placeholder.com/40x60"}" class="me-2" width="40" height="60">
          <span>${movie.title} (${movie.year || "N/A"})</span>
          <button class="btn btn-sm btn-outline-success ms-auto add-btn">Add</button>
        `;
        li.querySelector(".add-btn").addEventListener("click", async () => {
          const res = await fetch(
            `/add/?title=${encodeURIComponent(movie.title)}&year=${encodeURIComponent(movie.year)}&poster=${encodeURIComponent(movie.poster)}`
          );
          const result = await res.json();
          if (result.status === "added") {
            alert("✅ Added to watchlist!");
            suggestions.innerHTML = "";
          } else if (result.status === "exists") {
            alert("⚠️ Already in your watchlist");
          } else {
            alert("❌ Error adding movie");
          }
        });
        suggestions.appendChild(li);
      });
    } else {
      suggestions.innerHTML = `<li class="list-group-item bg-dark text-muted border-0">No results found</li>`;
    }
  } catch (err) {
    console.error("Error fetching movies:", err);
  }
});

