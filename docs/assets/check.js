'use strict';
const tr = document.documentElement.lang === 'tr';
const word = document.getElementById('word').textContent.replace(/\s+/g, '');
const position = document.getElementById('point');
const mark = document.getElementById('mark');
const readout = document.getElementById('at');
const verify = document.getElementById('run');
const result = document.getElementById('outcome');

function inspect() {
  const n = position.valueAsNumber;
  readout.value = 'c(' + n + ') = ' + word[n-1];
  mark.style.left = ((n - 0.5) / word.length * 100) + '%';
  position.setAttribute('aria-valuetext', readout.value);
}
position.addEventListener('input', inspect);
position.addEventListener('pointermove', event => {
  if (event.pointerType !== 'mouse' || event.buttons) return;
  const bounds = position.getBoundingClientRect();
  const index = Math.floor(word.length * (event.clientX - bounds.left) / bounds.width);
  position.value = index + 1;
  inspect();
});
inspect();

verify.hidden = false;
verify.addEventListener('click', () => {
  const digits = document.getElementById('word').textContent.replace(/\s+/g, '');
  if (!/^[0-5]{545}$/.test(digits) || new Set(digits).size !== 6) {
    result.textContent = tr ? 'Dizinin biçimi geçersiz.' : 'The digit string has an invalid format.';
    return;
  }
  let pairs = 0, equal = 0, bad = 0;
  for (let z = 2; z <= digits.length; z++) {
    for (let x = 1; x <= Math.floor(z / 2); x++) {
      const y = z - x;
      pairs++;
      if (x === y) equal++;
      if (digits[x-1] === digits[y-1] && digits[y-1] === digits[z-1]) bad++;
    }
  }
  const n = pairs.toLocaleString(tr ? 'tr-TR' : 'en-US');
  result.textContent = tr
    ? n + ' çift · ' + equal + ' eşit terimli çift · ' + bad + ' ihlal'
    : n + ' pairs · ' + equal + ' equal pairs · ' + bad + ' violations';
});
