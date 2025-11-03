'use strict';

require('./userentry.js');

function log(title, value) {
  console.log(title + ':', value);
}

try {
  log('validateInput ok', globalThis.validateInput('  Hello  ', { minLength: 1, maxLength: 50 }));
} catch (e) {
  log('validateInput error', e.message);
}

try {
  globalThis.validateInput('', { minLength: 1 });
  log('validateInput minLength', 'unexpected success');
} catch (e) {
  log('validateInput minLength error', e.message);
}

log('escapeHTML', globalThis.escapeHTML('<b>x & y</b>'));

const htmlInput = "<a href='javascript:alert(1)'>x</a><b>ok</b>";
log('sanitizeHTMLAllowList (no DOMParser, fallback escapes)', globalThis.sanitizeHTMLAllowList(htmlInput, {
  allowedTags: ['a', 'b'],
  allowedAttributes: ['href']
}));

const mockEl = { textContent: '', innerHTML: '' };
globalThis.safeSetText(mockEl, '  Hello <script>alert(1)</script>  ', { minLength: 1 });
log('safeSetText.textContent', mockEl.textContent);

globalThis.safeSetHTML(mockEl, '<b>bold</b><img src=x onerror=alert(1)>', {
  minLength: 1,
  allowList: { allowedTags: ['b', 'a'], allowedAttributes: ['href', 'title', 'target', 'rel'] }
});
log('safeSetHTML.innerHTML (fallback escapes)', mockEl.innerHTML);


