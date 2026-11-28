// Proofs by Claude: shared page script. Loaded with `defer` after KaTeX and its auto-render.
// 1. Typesets \( inline \) and \[ display \] maths with KaTeX, keeping trailing punctuation with
//    its formula.
// 2. Adds the light/dark toggle. Dark is the default; the choice is remembered per browser.
(function () {
  if (window.renderMathInElement) {
    renderMathInElement(document.body, {
      delimiters: [
        { left: "\\[", right: "\\]", display: true },
        { left: "\\(", right: "\\)", display: false }
      ],
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code", "option"],
      throwOnError: false
    });
    // Keep punctuation that follows inline maths on the same line as the formula, so a line
    // never starts with ", " or ". ".
    var formulas = document.querySelectorAll(".katex:not(.katex-display .katex)");
    for (var i = 0; i < formulas.length; i++) {
      var k = formulas[i];
      // auto-render puts each formula in a bare <span>; the punctuation follows that span.
      if (!k.nextSibling && k.parentNode.nodeName === "SPAN" && !k.parentNode.className &&
          k.parentNode.childNodes.length === 1) k = k.parentNode;
      var next = k.nextSibling;
      if (!next || next.nodeType !== 3) continue;
      // Move the punctuation (and any space before it) into the formula's last unbreakable piece,
      // set in the text face. Browsers break freely after an inline formula, even before a comma.
      var m = /^\s*([.,;:!?)’”]+)/.exec(next.nodeValue);
      if (!m) continue;
      var bases = formulas[i].querySelectorAll(".katex-html > .base");
      if (!bases.length) continue;
      var p = document.createElement("span");
      p.className = "punct";
      p.textContent = m[1];
      bases[bases.length - 1].appendChild(p);
      // KaTeX hides its visual layer from screen readers, so keep the punctuation for them.
      var sr = document.createElement("span");
      sr.className = "sr-only";
      sr.textContent = m[1];
      next.parentNode.insertBefore(sr, next);
      next.nodeValue = next.nodeValue.slice(m[0].length);
    }
  }

  var root = document.documentElement;
  var btn = document.createElement("button");
  btn.type = "button";
  btn.className = "theme-toggle";
  function label() {
    var light = root.getAttribute("data-theme") === "light";
    btn.textContent = light ? "Dark" : "Light";
    btn.setAttribute("aria-label", light ? "Switch to dark theme" : "Switch to light theme");
  }
  btn.addEventListener("click", function () {
    var light = root.getAttribute("data-theme") === "light";
    if (light) root.removeAttribute("data-theme"); else root.setAttribute("data-theme", "light");
    try { localStorage.setItem("theme", light ? "dark" : "light"); } catch (e) {}
    label();
  });
  label();
  document.body.appendChild(btn);
})();
