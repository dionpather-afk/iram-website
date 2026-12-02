// IRAM site — menu, footer year, enquiry form (no server needed)
(function () {
  var btn = document.querySelector('.menu-btn');
  var links = document.querySelector('.nav-links');
  if (btn && links) {
    btn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();

  var WA_NUMBER = '27680258804';
  var EMAIL = 'info@iram.org.za';

  function buildMessage(form) {
    var d = new FormData(form);
    return 'Hello IRAM,\n\n' +
      'Name: ' + (d.get('name') || '') + '\n' +
      'Phone: ' + (d.get('phone') || '') + '\n' +
      'Email: ' + (d.get('email') || '') + '\n' +
      'I am a: ' + (d.get('type') || '') + '\n\n' +
      (d.get('message') || '');
  }

  var form = document.getElementById('enquiry-form');
  if (form) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      if (!form.reportValidity()) return;
      var msg = buildMessage(form);
      window.open('https://wa.me/' + WA_NUMBER + '?text=' + encodeURIComponent(msg), '_blank', 'noopener');
    });
    var emailBtn = document.getElementById('send-email');
    if (emailBtn) {
      emailBtn.addEventListener('click', function () {
        if (!form.reportValidity()) return;
        var d = new FormData(form);
        var subject = 'Website enquiry from ' + (d.get('name') || '');
        window.location.href = 'mailto:' + EMAIL + '?subject=' + encodeURIComponent(subject) + '&body=' + encodeURIComponent(buildMessage(form));
      });
    }
  }
})();
