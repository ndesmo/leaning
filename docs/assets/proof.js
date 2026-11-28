// Proofs by Claude: shared page script. Loaded with `defer` after KaTeX and its auto-render.
// 1. Typesets \( inline \) and \[ display \] maths with KaTeX, keeping trailing punctuation with
//    its formula.
// 2. Adds the light/dark toggle. Dark is the default; the choice is remembered per browser.
// 3. Turns cited Lean names and reference keys into links with a preview popup: a Lean name shows
//    its statement (from assets/lean-index.json) and links to its lines in the source; a key such
//    as [ELU14, Cor. 1.3] shows the reference entry and links to it in the References.
(function () {
  var script = document.currentScript;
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

  // ---- 3. Preview popups -------------------------------------------------------------------
  var pop = document.createElement("div");
  pop.className = "pop";
  pop.id = "pop";
  pop.setAttribute("role", "tooltip");
  pop.hidden = true;
  document.body.appendChild(pop);
  var popFor = null, openTimer = 0, closeTimer = 0, lastPointer = "mouse";

  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function inside(node, sel) {
    for (var n = node.parentNode; n && n.nodeType === 1; n = n.parentNode) if (n.matches(sel)) return true;
    return false;
  }
  // Docstrings: `code` and **bold**, everything else as plain text.
  function docText(s, into) {
    var parts = s.split(/(`[^`]+`|\*\*[^*]+\*\*)/);
    for (var i = 0; i < parts.length; i++) {
      var t = parts[i];
      if (!t) continue;
      if (t.charAt(0) === "`") into.appendChild(el("code", null, t.slice(1, -1)));
      else if (t.slice(0, 2) === "**") into.appendChild(el("b", null, t.slice(2, -2)));
      else into.appendChild(document.createTextNode(t));
    }
  }

  function place(a) {
    var r = a.getClientRects()[0] || a.getBoundingClientRect();
    var vw = document.documentElement.clientWidth, vh = window.innerHeight;
    pop.style.width = Math.min(460, vw - 32) + "px";
    var w = pop.offsetWidth, h = pop.offsetHeight;
    var left = Math.max(16, Math.min(r.left, vw - 16 - w));
    var top = r.bottom + 6;
    if (top + h > vh - 8 && r.top - 6 - h > 8) top = r.top - 6 - h;
    pop.style.left = (left + window.pageXOffset) + "px";
    pop.style.top = (top + window.pageYOffset) + "px";
  }
  function show(a) {
    clearTimeout(closeTimer);
    if (popFor === a) return;
    pop.textContent = "";
    a._fill(pop);
    pop.hidden = false;
    popFor = a;
    a.setAttribute("aria-describedby", "pop");
    place(a);
  }
  function hide() {
    clearTimeout(openTimer);
    if (popFor) popFor.removeAttribute("aria-describedby");
    pop.hidden = true;
    popFor = null;
  }
  function later(f, ms) { return setTimeout(f, ms); }
  function wire(a, fill) {
    a._fill = fill;
    a.addEventListener("pointerenter", function (e) {
      if (e.pointerType !== "mouse") return;
      clearTimeout(closeTimer); clearTimeout(openTimer);
      openTimer = later(function () { show(a); }, 150);
    });
    a.addEventListener("pointerleave", function (e) {
      if (e.pointerType !== "mouse") return;
      clearTimeout(openTimer);
      closeTimer = later(hide, 250);
    });
    a.addEventListener("focus", function () { if (lastPointer === "key") show(a); });
    a.addEventListener("blur", function () { if (popFor === a) closeTimer = later(hide, 150); });
    // On a touch screen the first tap shows the popup; a second tap follows the link.
    a.addEventListener("click", function (e) {
      if (lastPointer === "touch" && popFor !== a) { e.preventDefault(); show(a); }
    });
  }
  pop.addEventListener("pointerenter", function () { clearTimeout(closeTimer); });
  pop.addEventListener("pointerleave", function (e) { if (e.pointerType === "mouse") closeTimer = later(hide, 250); });
  document.addEventListener("pointerdown", function (e) {
    lastPointer = e.pointerType === "mouse" ? "mouse" : "touch";
    if (popFor && !pop.contains(e.target) && !popFor.contains(e.target)) hide();
  }, true);
  document.addEventListener("keydown", function (e) {
    lastPointer = "key";
    if (e.key === "Escape" && popFor) { var a = popFor; hide(); a.focus(); }
  });
  window.addEventListener("resize", hide);

  // Reference keys. Each References entry gets an id; each known key inside [ ... ] in the text
  // becomes a link to it. What follows a key up to the next key (e.g. "Cor. 1.3") is its locator.
  var refs = {}, keys = [];
  var items = document.querySelectorAll("ol.refs li");
  for (var i = 0; i < items.length; i++) {
    var k = items[i].querySelector(".key");
    if (!k) continue;
    var key = k.textContent.replace(/^\s*\[|\]\s*$/g, "");
    if (!key) continue;
    if (!items[i].id) items[i].id = "ref-" + key.replace(/[^A-Za-z0-9]+/g, "-");
    refs[key] = items[i];
    keys.push(key);
  }
  keys.sort(function (x, y) { return y.length - x.length; });
  function keyAt(s) {
    for (var i = 0; i < keys.length; i++) {
      var k = keys[i];
      if (s.slice(0, k.length) === k && !/^[A-Za-z0-9]/.test(s.slice(k.length))) return k;
    }
    return null;
  }
  function citeFill(key, loc) {
    return function (p) {
      var head = el("div", "pop-head");
      head.appendChild(el("span", "pop-key", "[" + key + "]"));
      if (loc) head.appendChild(el("span", "pop-loc", "cited for " + loc));
      p.appendChild(head);
      var body = el("div", "pop-ref");
      var entry = refs[key].children;
      body.innerHTML = (entry.length > 1 ? entry[entry.length - 1] : refs[key]).innerHTML;
      p.appendChild(body);
    };
  }
  if (keys.length) {
    var walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    var texts = [];
    for (var t = walker.nextNode(); t; t = walker.nextNode()) {
      if (t.nodeValue.indexOf("[") < 0) continue;
      if (inside(t, "ol.refs, pre, code, a, script, style, .katex, .pop, button, head")) continue;
      texts.push(t);
    }
    for (var n = 0; n < texts.length; n++) {
      var node = texts[n], s = node.nodeValue, re = /\[([^\[\]]+)\]/g, m, frag = null, last = 0;
      while ((m = re.exec(s))) {
        var segs = m[1].split(/([,;]\s*)/), out = [], cur = null, any = false;
        for (var j = 0; j < segs.length; j++) {
          var seg = segs[j], lead = seg.match(/^\s*/)[0], k2 = (j % 2 === 0) ? keyAt(seg.slice(lead.length)) : null;
          if (k2) {
            any = true;
            cur = { key: k2, loc: [] };
            out.push(lead, cur, seg.slice(lead.length + k2.length));
            var rest = seg.slice(lead.length + k2.length).trim();
            if (rest) cur.loc.push(rest);
          } else {
            out.push(seg);
            if (cur && j % 2 === 0 && seg.trim()) cur.loc.push(seg.trim());
          }
        }
        if (!any) continue;
        frag = frag || document.createDocumentFragment();
        frag.appendChild(document.createTextNode(s.slice(last, m.index) + "["));
        for (var q = 0; q < out.length; q++) {
          if (typeof out[q] === "string") { if (out[q]) frag.appendChild(document.createTextNode(out[q])); continue; }
          var a = el("a", "cite", out[q].key);
          a.href = "#" + refs[out[q].key].id;
          wire(a, citeFill(out[q].key, out[q].loc.join(", ")));
          frag.appendChild(a);
        }
        frag.appendChild(document.createTextNode("]"));
        last = m.index + m[0].length;
      }
      if (!frag) continue;
      frag.appendChild(document.createTextNode(s.slice(last)));
      node.parentNode.replaceChild(frag, node);
    }
  }

  // Lean names: every <code> (outside Lean listings and links) whose text is in the index.
  if (!script || !window.fetch) return;
  fetch(new URL("lean-index.json", script.src).href).then(function (r) {
    if (!r.ok) throw new Error(r.status);
    return r.json();
  }).then(function (idx) {
    var codes = document.querySelectorAll("code");
    for (var i = 0; i < codes.length; i++) {
      var c = codes[i], e = idx.names[c.textContent];
      if (!e || inside(c, "pre, a, .pop")) continue;
      var a = el("a", "lean-ref");
      if (e.m) {
        a.href = "https://leanprover-community.github.io/mathlib4_docs/find/?pattern=" +
          encodeURIComponent(c.textContent) + "#doc";
      } else {
        a.href = idx.repo + e.f + "#L" + e.a + "-L" + e.b;
      }
      c.parentNode.replaceChild(a, c);
      a.appendChild(c);
      wire(a, leanFill(e, c.textContent, a.href));
    }
  }).catch(function () {});

  function leanFill(e, cited, href) {
    return function (p) {
      var head = el("div", "pop-head");
      head.appendChild(el("span", "ev lean", e.m ? "Mathlib" : "Lean"));
      head.appendChild(el("code", "pop-name", e.n || cited));
      p.appendChild(head);
      if (e.m) {
        p.appendChild(el("p", "pop-doc", "A Mathlib declaration. The site checks only that a Mathlib " +
          "declaration has this name; the link searches the Mathlib documentation for it."));
      } else {
        if (e.d) { var d = el("p", "pop-doc"); docText(e.d, d); p.appendChild(d); }
        var pre = el("pre", "lean"); pre.appendChild(el("code", null, e.s)); p.appendChild(pre);
      }
      var foot = el("p", "pop-foot"), link = el("a", null, e.m ? "Search the Mathlib docs" :
        e.f.replace(/^.*\//, "") + ", lines " + e.a + "–" + e.b);
      link.href = href;
      foot.appendChild(link);
      p.appendChild(foot);
    };
  }
})();
