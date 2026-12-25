/* AI video course page: show the first guides, open the rest with a button.
   Without this script every guide is visible. */
(function () {
  var grid = document.querySelector('#resources .vc-grid'), more = document.getElementById('vcMore');
  if (!grid || !more || grid.children.length < 7) return;
  more.textContent = 'Show all ' + grid.children.length + ' guides';
  grid.classList.add('short');
  more.hidden = false;
  more.addEventListener('click', function () {
    var next = [].find.call(grid.children, function (c) { return !c.getClientRects().length; });
    grid.classList.remove('short');
    more.hidden = true;
    if (next) next.focus({ preventScroll: true });
  });
})();
