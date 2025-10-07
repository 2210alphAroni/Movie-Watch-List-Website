// clear watchlist

const csrfToken = document.querySelector('meta[name="csrf-token"]').getAttribute('content');
  document.getElementById('confirmClearBtn').addEventListener('click', async () => {
    try {
      const res = await fetch('/clear/', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
          'X-CSRFToken': csrfToken
        }
      });
      const result = await res.json();
      if(result.status === 'cleared'){
        location.reload();
      } else {
        alert("Failed to clear watchlist!");
      }
    } catch(err){
      console.error(err);
      alert("Error clearing watchlist");
    }
  });
