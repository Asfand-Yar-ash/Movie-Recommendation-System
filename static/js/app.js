document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.quick-user').forEach(function (btn) {
    btn.addEventListener('click', function () {
      var user = this.getAttribute('data-user');
      var input = document.getElementById('user_id');
      if (input) {
        input.value = user;
        input.focus();
      }
    });
  });

  function loadMovieDetails(movieId, rating) {
    fetch(`/movie/${movieId}?rating=${rating}`)
      .then((response) => response.json())
      .then((data) => {
        document.getElementById('modalTitle').textContent = data.title;
        document.getElementById('modalGenres').textContent = data.genres;
        document.getElementById('modalOverview').textContent = data.overview;
        document.getElementById('modalRelease').textContent = data.release_date;
        document.getElementById('modalRuntime').textContent = data.runtime ? data.runtime + ' min' : 'N/A';
        document.getElementById('modalRating').textContent = rating;
        const poster = document.getElementById('modalPoster');
        const backdrop = document.getElementById('modalBackdrop');
        if (data.poster_path) {
          poster.src = `https://image.tmdb.org/t/p/w500${data.poster_path}`;
        } else {
          poster.src = '';
        }
        backdrop.style.backgroundImage = data.backdrop_path ? `linear-gradient(180deg, rgba(3,6,18,0.95) 0%, rgba(3,6,18,0.7) 100%), url('https://image.tmdb.org/t/p/original${data.backdrop_path}')` : 'none';
        const modal = new bootstrap.Modal(document.getElementById('movieDetailsModal'));
        modal.show();
      });
  }

  document.querySelectorAll('.movie-card').forEach(function (card) {
    card.addEventListener('click', function () {
      const movieId = this.dataset.movieId;
      const rating = this.dataset.rating || 'N/A';
      loadMovieDetails(movieId, rating);
    });
  });
});
