const launcher = document.getElementById('shell-launch');
const panel = document.getElementById('shell');
const frame = panel.querySelector('iframe');
const shellUrl = new URL('https://shell.koun.is/');
function focusTerminal() {
  if (!panel.open) return;
  frame.focus({ preventScroll: true });
  frame.contentWindow.postMessage('shell:focus-prompt', shellUrl.origin);
}
frame.addEventListener('load', focusTerminal);
panel.addEventListener('click', event => {
  if (event.target === panel) panel.close();
});
launcher.addEventListener('click', () => {
  if (panel.open) {
    panel.close();
    return;
  }
  panel.append(launcher);
  panel.showModal();
  launcher.setAttribute('aria-expanded', 'true');

  if (!frame.hasAttribute('src')) frame.src = shellUrl.href;
  focusTerminal();
});
panel.addEventListener('close', () => {
  panel.before(launcher);
  launcher.setAttribute('aria-expanded', 'false');
  launcher.focus();
});
