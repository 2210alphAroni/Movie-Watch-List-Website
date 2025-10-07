document.getElementById('saveEditBtn').addEventListener('click', async () => {
    const id = document.getElementById('editMovieId').value;
    const title = document.getElementById('editTitle').value;
    const year = document.getElementById('editYear').value;
    const poster = document.getElementById('editPoster').src;

    const csrfToken = document.querySelector('[name=csrfmiddlewaretoken]').value;

    const formData = new FormData();
    formData.append('id', id);
    formData.append('title', title);
    formData.append('year', year);
    formData.append('poster', poster);

    const res = await fetch('/update_movie/', {
        method: 'POST',
        headers: {
            'X-CSRFToken': csrfToken
        },
        body: formData
    });

    const result = await res.json();
    if (result.status === 'success') {
        location.reload();  // reload page to see changes
    } else {
        alert('Failed to update movie.');
    }
});
