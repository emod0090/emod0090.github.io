const form = document.querySelector('form');
const statusText = form.querySelector('[role=status]');
const submit = form.querySelector('button');
form.onsubmit = async event => {
  event.preventDefault();
  if (submit.disabled) return;
  if (!form.elements.message.value.trim()) {
    statusText.textContent = 'Bitte geben Sie eine Nachricht ein.';
    form.elements.message.focus();
    return;
  }
  submit.disabled = true;
  statusText.textContent = 'Ihre Anfrage wird gesendet …';
  try {
    const response = await fetch(form.action, {
      method:'POST', body:new FormData(form), headers:{Accept:'application/json'},
      signal:AbortSignal.timeout(20000)
    });
    if (!response.ok || (await response.json()).success !== true) throw new Error();
    form.reset();
    window.location.assign('danke.html');
  } catch {
    statusText.textContent = 'Der Versand konnte nicht bestätigt werden. Bitte versuchen Sie es erneut oder kontaktieren Sie uns per E-Mail.';
  } finally {
    submit.disabled = false;
  }
};
