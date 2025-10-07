document.querySelectorAll('.edit-btn').forEach(btn => {
    btn.addEventListener('click', () => {
        const movieId = btn.dataset.id;
        const title = btn.dataset.title;
        const year = btn.dataset.year;
        const poster = btn.dataset.poster;

        document.getElementById('editMovieId').value = movieId;
        document.getElementById('editTitle').value = title;
        document.getElementById('editYear').value = year;

        // Set poster image
        document.getElementById('editPoster').src = poster || '/static/no-poster.png';

        // Show modal
        const editModal = new bootstrap.Modal(document.getElementById('editModal'));
        editModal.show();
    });
});

