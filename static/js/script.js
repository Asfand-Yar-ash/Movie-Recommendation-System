document.addEventListener('DOMContentLoaded', function () {
  document.querySelectorAll('.quick-user').forEach(function (btn) {
    btn.addEventListener('click', function (e) {
      var user = this.getAttribute('data-user');
      var input = document.getElementById('user_id');
      if (input) {
        input.value = user;
        input.focus();
      }
    });
  });
});
