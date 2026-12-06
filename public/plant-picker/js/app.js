(function () {
  'use strict';
  var PLANTS = window.PLANTS;
  var CATS = [['all', 'All'], ['leafy', 'Leafy greens'], ['herb', 'Herbs'], ['fruiting', 'Fruiting veg'], ['flower', 'Flowers'], ['other', 'Other veg']];
  var SEASONS = [['all', 'Any season'], ['cool', 'Cool season'], ['warm', 'Warm season']];
  var TIERS = ['Top', 'Middle', 'Bottom']; // shown top to bottom
  var KEY = 'plant-picker-v1';
  var byName = {};
  PLANTS.forEach(function (p) { byName[p.name] = p; });

  var state = { cat: 'all', season: 'all', tower: { Top: [], Middle: [], Bottom: [] } };
  try {
    var saved = JSON.parse(localStorage.getItem(KEY) || 'null');
    if (saved && saved.tower) TIERS.forEach(function (t) {
      state.tower[t] = (saved.tower[t] || []).filter(function (n) { return byName[n]; });
    });
  } catch (e) { /* ignore */ }

  function $(id) { return document.getElementById(id); }
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text != null) e.textContent = text;
    return e;
  }
  function save() { try { localStorage.setItem(KEY, JSON.stringify({ tower: state.tower })); } catch (e) { /* ignore */ } }
  function onTower() { return [].concat(state.tower.Top, state.tower.Middle, state.tower.Bottom); }
  function range(r, unit) { return r[0] === r[1] ? r[0] + (unit || '') : r[0] + '–' + r[1] + (unit || ''); }

  // shared window of a list of plants: {ph:[lo,hi], ppm:[lo,hi], ok}
  function windowOf(names) {
    var ps = names.map(function (n) { return byName[n]; });
    var w = { ph: [-Infinity, Infinity], ppm: [-Infinity, Infinity] };
    ps.forEach(function (p) {
      w.ph = [Math.max(w.ph[0], p.ph[0]), Math.min(w.ph[1], p.ph[1])];
      w.ppm = [Math.max(w.ppm[0], p.ppm[0]), Math.min(w.ppm[1], p.ppm[1])];
    });
    w.ok = w.ph[0] <= w.ph[1] && w.ppm[0] <= w.ppm[1];
    return w;
  }

  function add(name, tier) {
    if (onTower().indexOf(name) !== -1) return;
    var p = byName[name];
    tier = tier || p.pos[0] || 'Middle';
    state.tower[tier].push(name);
    save(); render();
  }
  function remove(name) {
    TIERS.forEach(function (t) { state.tower[t] = state.tower[t].filter(function (n) { return n !== name; }); });
    save(); render();
  }

  function chips(host, defs, key) {
    host.textContent = '';
    defs.forEach(function (d) {
      var b = el('button', 'chip', d[1]);
      b.type = 'button';
      b.setAttribute('aria-pressed', String(state[key] === d[0]));
      b.addEventListener('click', function () { state[key] = d[0]; render(); });
      host.appendChild(b);
    });
  }

  function visible() {
    return PLANTS.filter(function (p) {
      return (state.cat === 'all' || p.cat === state.cat) && (state.season === 'all' || p.season === state.season);
    });
  }

  function card(p) {
    var b = el('button', 'plant');
    b.type = 'button';
    b.draggable = true;
    b.dataset.cat = p.cat;
    if (onTower().indexOf(p.name) !== -1) b.classList.add('on');
    b.appendChild(el('div', 'n', p.name));
    var m = 'pH ' + range(p.ph) + ' · ' + range(p.ppm) + ' ppm';
    b.appendChild(el('div', 'm', m));
    var d = p.dtm ? range(p.dtm, ' days') : 'buy as starts';
    b.appendChild(el('div', 'm', d + ' · ' + (p.spring ? 'spring only' : p.pos.join('/')) + (p.support ? ' + support' : '')));
    if (p.note) b.title = p.note;
    b.addEventListener('click', function () { add(p.name); });
    b.addEventListener('dragstart', function (e) {
      e.dataTransfer.setData('text/plain', p.name);
      e.dataTransfer.effectAllowed = 'copyMove';
      b.classList.add('dragging');
    });
    b.addEventListener('dragend', function () { b.classList.remove('dragging'); });
    return b;
  }

  function renderTower() {
    var host = $('tower');
    host.textContent = '';
    var w = windowOf(onTower());
    TIERS.forEach(function (t) {
      var tier = el('div', 'tier');
      tier.appendChild(el('h3', null, t));
      state.tower[t].forEach(function (n) {
        var p = byName[n];
        var s = el('div', 'slot');
        s.dataset.cat = p.cat;
        s.draggable = true;
        s.appendChild(el('span', 't', n));
        if (p.pos.length && p.pos.indexOf(t) === -1) s.appendChild(el('span', 'flag', 'usually ' + p.pos.join('/').toLowerCase()));
        if (onTower().length > 1 && !w.ok) {
          var others = windowOf(onTower().filter(function (x) { return x !== n; }));
          var alone = windowOf([n]);
          var lo = Math.max(alone.ph[0], others.ph[0]) <= Math.min(alone.ph[1], others.ph[1]) &&
                   Math.max(alone.ppm[0], others.ppm[0]) <= Math.min(alone.ppm[1], others.ppm[1]);
          if (others.ok && !lo) s.classList.add('bad');
        }
        var x = el('button', null, '×');
        x.type = 'button'; x.setAttribute('aria-label', 'Remove ' + n);
        x.addEventListener('click', function () { remove(n); });
        s.appendChild(x);
        s.addEventListener('dragstart', function (e) { e.dataTransfer.setData('text/plain', n); e.dataTransfer.effectAllowed = 'move'; });
        tier.appendChild(s);
      });
      tier.addEventListener('dragover', function (e) { e.preventDefault(); tier.classList.add('over'); });
      tier.addEventListener('dragleave', function () { tier.classList.remove('over'); });
      tier.addEventListener('drop', function (e) {
        e.preventDefault(); tier.classList.remove('over');
        var n = e.dataTransfer.getData('text/plain');
        if (!byName[n]) return;
        remove(n); add(n, t);
      });
      host.appendChild(tier);
    });
  }

  function renderVerdict() {
    var v = $('verdict');
    v.textContent = '';
    v.className = 'verdict';
    var names = onTower();
    if (!names.length) { v.appendChild(el('p', 'muted', 'Add plants to see the pH and nutrient window they share.')); return; }
    var w = windowOf(names);
    var head = el('p');
    var st = el('strong', w.ok ? 'ok' : 'bad', w.ok ? 'They can share a solution.' : 'These do not overlap.');
    head.appendChild(st);
    v.appendChild(head);
    v.classList.add(w.ok ? 'ok' : 'bad');
    if (w.ok) {
      v.appendChild(el('p', null, 'pH ' + range(w.ph) + ', ' + range(w.ppm) + ' ppm.'));
    } else {
      var why = [];
      if (w.ph[0] > w.ph[1]) why.push('no common pH');
      if (w.ppm[0] > w.ppm[1]) why.push('no common ppm');
      v.appendChild(el('p', null, why.join(' and ') + '. Try removing the plant outlined in red, or keep warm- and cool-season plants in separate towers.'));
    }
    var seasons = {};
    names.forEach(function (n) { seasons[byName[n].season] = 1; });
    if (seasons.cool && seasons.warm) v.appendChild(el('p', 'muted', 'Mixes cool- and warm-season plants.'));
    if (names.some(function (n) { return byName[n].support; })) v.appendChild(el('p', 'muted', 'Some of these need a trellis or support.'));
  }

  function surprise() {
    var cur = onTower();
    var pool = visible().filter(function (p) {
      return cur.indexOf(p.name) === -1 && windowOf(cur.concat(p.name)).ok;
    });
    if (!pool.length) { $('verdict').appendChild(el('p', 'muted', 'Nothing in this filter fits the current tower.')); return; }
    var p = pool[Math.floor(Math.random() * pool.length)];
    add(p.name);
  }

  function render() {
    chips($('cats'), CATS, 'cat');
    chips($('seasons'), SEASONS, 'season');
    var list = visible();
    $('count').textContent = '(' + list.length + ')';
    var g = $('grid');
    g.textContent = '';
    list.forEach(function (p) { g.appendChild(card(p)); });
    if (!list.length) g.appendChild(el('p', 'muted', 'No plants match this filter.'));
    renderTower();
    renderVerdict();
  }

  $('surprise').addEventListener('click', surprise);
  $('clear').addEventListener('click', function () { state.tower = { Top: [], Middle: [], Bottom: [] }; save(); render(); });
  render();
})();
