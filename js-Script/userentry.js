(function (global) {
  'use strict';

  const DEFAULTS = {
    trim: true,
    minLength: 0,
    maxLength: 1000,
    pattern: null, // RegExp opcional para validar caracteres/formatos
  };

  function normalizeOptions(options) {
    const normalized = Object.assign({}, DEFAULTS, options || {});
    if (normalized.pattern && !(normalized.pattern instanceof RegExp)) {
      throw new TypeError('pattern deve ser uma RegExp.');
    }
    if (typeof normalized.minLength !== 'number' || typeof normalized.maxLength !== 'number') {
      throw new TypeError('minLength e maxLength devem ser números.');
    }
    if (normalized.minLength < 0 || normalized.maxLength < normalized.minLength) {
      throw new RangeError('Parâmetros de comprimento inválidos.');
    }
    return normalized;
  }

  function validateInput(userInput, options) {
    const opts = normalizeOptions(options);
    let value = typeof userInput === 'string' ? userInput : String(userInput);
    if (opts.trim) value = value.trim();

    const length = value.length;
    if (length < opts.minLength) {
      throw new Error(`Entrada muito curta (mínimo: ${opts.minLength}).`);
    }
    if (length > opts.maxLength) {
      throw new Error(`Entrada muito longa (máximo: ${opts.maxLength}).`);
    }
    if (opts.pattern && !opts.pattern.test(value)) {
      throw new Error('Entrada contém caracteres inválidos.');
    }

    return value;
  }

  function escapeHTML(value) {
    const map = {
      '&': '&amp;',
      '<': '&lt;',
      '>': '&gt;',
      '"': '&quot;',
      "'": '&#39;',
      '/': '&#x2F;',
    };
    return value.replace(/[&<>"'\/]/g, function (ch) { return map[ch]; });
  }

  function isSafeUrl(url) {
    if (typeof url !== 'string') return false;
    const trimmed = url.trim().toLowerCase();
    if (trimmed.startsWith('javascript:') || trimmed.startsWith('data:') || trimmed.startsWith('vbscript:')) {
      return false;
    }
    if (trimmed.startsWith('http:') || trimmed.startsWith('https:') || trimmed.startsWith('mailto:') || trimmed.startsWith('tel:')) {
      return true;
    }
    if (trimmed.startsWith('/') || trimmed.startsWith('#') || trimmed === '') {
      return true;
    }
    return false;
  }

  function sanitizeHTMLAllowList(html, allowList) {
    const cfg = Object.assign(
      {
        allowedTags: [], // Ex.: ['b', 'i', 'em', 'strong', 'u', 'a', 'p', 'br']
        allowedAttributes: [], // Ex.: ['href', 'title', 'target', 'rel']
      },
      allowList || {}
    );

    const allowedTags = new Set(cfg.allowedTags.map(function (t) { return String(t).toLowerCase(); }));
    const allowedAttrs = new Set(cfg.allowedAttributes.map(function (a) { return String(a).toLowerCase(); }));

    if (allowedTags.size === 0) {
      return escapeHTML(html);
    }

    if (typeof DOMParser === 'undefined') {
      return escapeHTML(html);
    }

    const parser = new DOMParser();
    const doc = parser.parseFromString(html, 'text/html');
    const container = doc.body;

    (function cleanse(node) {
      var child = node.firstChild;
      while (child) {
        var next = child.nextSibling;
        if (child.nodeType === 1) {
          var el = child;
          var tag = el.nodeName.toLowerCase();
          if (!allowedTags.has(tag)) {
            var textNode = doc.createTextNode(el.textContent || '');
            el.parentNode.replaceChild(textNode, el);
          } else {
            var attrs = Array.prototype.slice.call(el.attributes);
            for (var i = 0; i < attrs.length; i++) {
              var attr = attrs[i];
              var name = attr.name.toLowerCase();
              var value = attr.value;

              if (name.indexOf('on') === 0) {
                el.removeAttribute(attr.name);
                continue;
              }
              if (name === 'style') {
                el.removeAttribute(attr.name);
                continue;
              }
              if (!allowedAttrs.has(name)) {
                el.removeAttribute(attr.name);
                continue;
              }
              if ((name === 'href' || name === 'src') && !isSafeUrl(value)) {
                el.removeAttribute(attr.name);
                continue;
              }
              if (name === 'target') {
                var safeTargets = ['_blank', '_self', '_parent', '_top'];
                if (safeTargets.indexOf(value) === -1) {
                  el.setAttribute('target', '_self');
                }
                if (value === '_blank') {
                  el.setAttribute('rel', 'noopener noreferrer');
                }
              }
            }
          }
        }
        child = next;
      }
      var elementChild = node.firstElementChild;
      while (elementChild) {
        var nextElement = elementChild.nextElementSibling;
        cleanse(elementChild);
        elementChild = nextElement;
      }
    })(container);

    return container.innerHTML;
  }

  function safeSetText(targetElement, userInput, options) {
    if (!targetElement) throw new Error('Elemento de destino é obrigatório.');
    var value = validateInput(userInput, options);
    targetElement.textContent = value;
  }

  function safeSetHTML(targetElement, userInput, options) {
    if (!targetElement) throw new Error('Elemento de destino é obrigatório.');
    var value = validateInput(userInput, options);
    var allowList = (options && options.allowList) || {};
    var sanitized = sanitizeHTMLAllowList(value, allowList);
    targetElement.innerHTML = sanitized;
  }

  global.validateInput = validateInput;
  global.escapeHTML = escapeHTML;
  global.sanitizeHTMLAllowList = sanitizeHTMLAllowList;
  global.safeSetText = safeSetText;
  global.safeSetHTML = safeSetHTML;
})(typeof window !== 'undefined' ? window : globalThis);


