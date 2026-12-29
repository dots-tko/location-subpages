// "See all" toggles for FAQ lists on the sub-pages.
document.querySelectorAll('.see-all').forEach(function (btn) {
  btn.addEventListener('click', function () {
    var box = btn.previousElementSibling;
    var open = btn.getAttribute('aria-expanded') === 'true';
    box.classList.toggle('show-all', !open);
    btn.setAttribute('aria-expanded', String(!open));
  });
});
