// Run in the Flow tab. Replace PROMPTS with the shot prompts (each starting "Shot NN.").
window.__P = PROMPTS;
window.__fill = i => {
  const t = document.querySelector('[role=textbox]'); t.focus();
  document.execCommand('selectAll'); document.execCommand('insertText', false, __P[i]);
  return t.innerText.length;
};
// Per shot: __fill(i) -> wait 2 s -> real-click the send arrow -> wait 5 s -> textbox length should be 1.
