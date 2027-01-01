// The page, as one string. index.js replaces __NONCE__ on every response.
//
// Sized in --u, 1% of the screen's height on a 4:3 landscape screen, because the tablet's pixel
// ratio is unknown. No animation, gradients, web fonts or pale greys: e-ink shows them badly.
// The script avoids new syntax (no ?. ?? or flex gap in the CSS) in case the tablet's WebView is old.

export const PAGE_HTML = String.raw`<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex, nofollow">
<meta name="referrer" content="no-referrer">
<title>Dashboard</title>
<link rel="icon" href="data:,">
<style nonce="__NONCE__">
:root { --u: 1vh; }
@media (max-aspect-ratio: 4/3) { :root { --u: .75vw; } }
* { box-sizing: border-box; margin: 0; padding: 0; }
[hidden] { display: none !important; }
html, body { height: 100%; overflow: hidden; background: #fff; color: #000; }
body {
  font: 500 calc(var(--u) * 3.6)/1.15 Roboto, "Helvetica Neue", Arial, sans-serif;
  display: flex; flex-direction: column; padding: calc(var(--u) * 2) calc(var(--u) * 2.4) calc(var(--u) * 1.2);
  -webkit-user-select: none; user-select: none; cursor: default;
}
b, strong, h1, h2 { font-weight: 700; }
svg { display: block; }
.icon { fill: none; stroke: #000; stroke-width: 4; stroke-linecap: round; stroke-linejoin: round; }

/* Date and weather */
header { display: flex; align-items: center; justify-content: space-between; flex: none; height: calc(var(--u) * 20.5); }
#weekday { font-size: calc(var(--u) * 11); line-height: 1; letter-spacing: -.02em; }
#date { font-size: calc(var(--u) * 6.4); line-height: 1.1; margin-top: calc(var(--u) * .8); font-weight: 500; }
#wx { display: flex; align-items: center; }
#wx-icon svg { width: calc(var(--u) * 17); height: calc(var(--u) * 17); }
#temp { font-size: calc(var(--u) * 16.5); line-height: 1; font-weight: 700; letter-spacing: -.04em; margin: 0 calc(var(--u) * 3) 0 calc(var(--u) * 1.4); }
#wx-facts { font-size: calc(var(--u) * 4); line-height: 1.22; white-space: nowrap; }
#wx-text { font-weight: 700; }
#wx-hilo b { font-size: calc(var(--u) * 5); }
#wx-sun { display: flex; align-items: center; }
#wx-sun svg { width: calc(var(--u) * 4.2); height: calc(var(--u) * 4.2); margin-right: calc(var(--u) * 1); stroke-width: 6; }

/* Alert: the one reversed block, so it can't be missed */
#alert {
  flex: none; background: #000; color: #fff; font-size: calc(var(--u) * 4.8); font-weight: 700; line-height: 1;
  padding: calc(var(--u) * 1.5) calc(var(--u) * 2); margin-bottom: calc(var(--u) * 1.6);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}

/* Days */
main { flex: 1 1 0; min-height: 0; display: flex; border-top: calc(var(--u) * .5) solid #000; }
.day { display: flex; flex-direction: column; min-width: 0; min-height: 0; padding-top: calc(var(--u) * 1.5); }
#today { flex: 0 0 38.5%; padding-right: calc(var(--u) * 1.6); }
#today h2 { font-size: calc(var(--u) * 4.6); line-height: 1; margin-bottom: calc(var(--u) * 1.4); }
#next { flex: 1 1 0; min-width: 0; display: flex; }
#next .day { flex: 1 1 0; border-left: calc(var(--u) * .25) solid #000; padding-left: calc(var(--u) * 1); padding-right: calc(var(--u) * .6); }
#next .day:first-child { border-left-width: calc(var(--u) * .5); }
#next h2 { font-size: calc(var(--u) * 4.6); line-height: 1; white-space: nowrap; }
.fc { display: flex; align-items: center; height: calc(var(--u) * 10); flex: none; }
.fc svg { width: calc(var(--u) * 8.4); height: calc(var(--u) * 8.4); margin-right: calc(var(--u) * 1); flex: none; }
.fc div { font-size: calc(var(--u) * 4); line-height: 1.08; white-space: nowrap; }
.fc b { font-size: calc(var(--u) * 4.8); }
.pop { flex: none; height: calc(var(--u) * 4); font-size: calc(var(--u) * 3.4); line-height: 1.1; white-space: nowrap; }
.gap { flex: none; height: calc(var(--u) * 1); }
.list { flex: 1 1 0; min-height: 0; overflow: hidden; }
.ev { border-left: calc(var(--u) * 1.3) solid #000; padding-left: calc(var(--u) * 1); margin-bottom: calc(var(--e) * .34); }
#today .ev { border-left-width: calc(var(--u) * 1.8); padding-left: calc(var(--u) * 1.4); }
.when { font-size: calc(var(--e) * .7); line-height: 1.15; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.title {
  font-size: var(--e); line-height: 1.1; font-weight: 700; max-height: 2.2em;
  display: -webkit-box; -webkit-box-orient: vertical; -webkit-line-clamp: 2; overflow: hidden;
  word-wrap: break-word; overflow-wrap: break-word; -webkit-hyphens: auto; hyphens: auto;
}
/* Busy day: time and title share a line */
.dense .ev { display: flex; margin-bottom: calc(var(--e) * .26); }
.dense .when { flex: none; overflow: visible; min-width: 4.1em; padding-right: .4em; font-size: calc(var(--e) * .8); line-height: 1.375; }
.dense .title { flex: 1 1 0; min-width: 0; }
.one .title { -webkit-line-clamp: 1; max-height: 1.1em; word-break: break-all; }
#next .list, #next .fc, #next .pop, .dense { font-family: "Roboto Condensed", sans-serif-condensed, "Arial Narrow", Roboto, Arial, sans-serif; }
.more, .none { font-size: calc(var(--e) * .85); line-height: 1.15; white-space: nowrap; }
.more { font-weight: 700; }
.none { white-space: normal; }

/* Stock */
#stock { flex: none; display: flex; align-items: center; height: calc(var(--u) * 12); border-top: calc(var(--u) * .5) solid #000; white-space: nowrap; }
#sym { font-size: calc(var(--u) * 6.4); font-weight: 700; margin-right: calc(var(--u) * 2.6); }
#price { font-size: calc(var(--u) * 6.4); margin-right: calc(var(--u) * 2.6); }
#chg { display: flex; align-items: center; font-size: calc(var(--u) * 4.8); font-weight: 700; }
#chg svg { width: calc(var(--u) * 3.8); height: calc(var(--u) * 3.8); margin-right: calc(var(--u) * 1); }
#spark { flex: 1 1 0; min-width: 0; height: calc(var(--u) * 8); margin: 0 calc(var(--u) * 2.6); }
#spark svg { width: 100%; height: 100%; overflow: visible; }
#spark polyline { fill: none; stroke: #000; stroke-width: 3; stroke-linejoin: round; stroke-linecap: round; vector-effect: non-scaling-stroke; }
#bar { font-size: calc(var(--u) * 3.3); line-height: 1.2; text-align: right; }

/* Legend, "as of" notes, credit */
footer {
  flex: none; display: flex; align-items: center; justify-content: space-between; border-top: calc(var(--u) * .25) solid #000;
  padding-top: calc(var(--u) * 1); font-size: calc(var(--u) * 2.9); line-height: 1.2; min-height: calc(var(--u) * 4.6);
}
#legend { display: flex; flex: none; max-width: 68%; overflow: hidden; }
.key { display: flex; align-items: center; margin-right: calc(var(--u) * 2.4); font-weight: 700; white-space: nowrap; }
.key i { width: calc(var(--u) * 3.4); height: calc(var(--u) * 2.4); margin-right: calc(var(--u) * .8); background: #000; }
#notes { flex: none; border-top: calc(var(--u) * .25) solid #000; padding: calc(var(--u) * .8) 0; font-size: calc(var(--u) * 3.2); line-height: 1.15; font-weight: 700; }
#credit { flex: none; font-size: calc(var(--u) * 2.1); margin-left: calc(var(--u) * 2); color: #333; }

#offline { flex: none; border: calc(var(--u) * .5) solid #000; padding: calc(var(--u) * .9) calc(var(--u) * 1.5); margin-bottom: calc(var(--u) * 1); font-weight: 700; }
#wait { position: fixed; top: 0; right: 0; bottom: 0; left: 0; background: #fff; display: flex; align-items: center; justify-content: center; font-size: calc(var(--u) * 6); font-weight: 700; text-align: center; padding: calc(var(--u) * 8); }
#flash { position: fixed; top: 0; right: 0; bottom: 0; left: 0; }
#flash.black { background: #000; }
#flash.white { background: #fff; }
</style>
</head>
<body>
<div id="offline" hidden></div>
<header>
  <div><h1 id="weekday"></h1><div id="date"></div></div>
  <div id="wx" hidden>
    <div id="wx-icon"></div><div id="temp"></div>
    <div id="wx-facts"><div id="wx-text"></div><div id="wx-hilo"></div><div id="wx-rain"></div><div id="wx-sun"></div></div>
  </div>
</header>
<div id="alert" hidden></div>
<main>
  <section id="today" class="day"><h2>Today</h2><div class="list"></div></section>
  <div id="next"></div>
</main>
<section id="stock" hidden>
  <div id="sym"></div><div id="price"></div><div id="chg"></div><div id="spark"></div><div id="bar"></div>
</section>
<div id="notes" hidden></div>
<footer><div id="legend"></div><div id="credit">Weather: Open-Meteo.com (CC BY 4.0)</div></footer>
<div id="wait">Loading&hellip;</div>
<div id="flash" hidden></div>
<script nonce="__NONCE__">
(function () {
  'use strict';
  var MIN = 60 * 1000, HOUR = 60 * MIN;
  var POLL = 15 * MIN, RETRY = 2 * MIN, FLASH = 6 * HOUR, RELOAD = 24 * HOUR;
  var CLOUD = '<path d="M18 46a10 10 0 0 1 0-20 15 15 0 0 1 28-3 11.5 11.5 0 0 1 1 23z"/>';
  var CLOUD_UP = '<path d="M18 38a9.500 9.500 0 0 1 0-19 15 15 0 0 1 28-3 11 11 0 0 1 1 22z"/>';
  var ICONS = {
    clear: '<circle cx="32" cy="32" r="12"/><path d="M32 5v8M32 51v8M5 32h8M51 32h8M13 13l5.500 5.500M45.500 45.500L51 51M13 51l5.500-5.500M45.500 18.500L51 13"/>',
    night: '<path d="M50 39A22 22 0 1 1 27 12a18 18 0 0 0 23 27z"/>',
    partly: '<path d="M24 6v5M8.500 12.500l3.500 3.500M39.500 12.500L36 16M3 28h5M14 32a10.500 10.500 0 1 1 20-7"/><path d="M24 54a8.500 8.500 0 0 1 0-17 13 13 0 0 1 24-2.500 10 10 0 0 1 1 19.500z"/>',
    cloudy: CLOUD,
    fog: '<path d="M10 16h44M18 27h36M10 38h36M18 49h36"/>',
    drizzle: CLOUD_UP + '<path d="M21 46v3M32 46v3M43 46v3M26.500 55v3M37.500 55v3"/>',
    rain: CLOUD_UP + '<path d="M22 46l-4 12M33 46l-4 12M44 46l-4 12"/>',
    snow: CLOUD_UP + '<path d="M20 46v9M16 48.200l8 4.600M24 48.200l-8 4.600M42 46v9M38 48.200l8 4.600M46 48.200l-8 4.600M31 53v9M27 55.200l8 4.600M35 55.200l-8 4.600"/>',
    storm: CLOUD_UP + '<path d="M34 42l-8 10h11l-7 10"/>'
  };
  function $(id) { return document.getElementById(id); }
  function icon(name) { return '<svg class="icon" viewBox="0 0 64 64" aria-hidden="true">' + (ICONS[name] || ICONS.cloudy) + '</svg>'; }
  // Text from the calendar only ever goes in through textContent.
  function el(tag, cls, text) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = text;
    return e;
  }
  function empty(e) { while (e.firstChild) e.removeChild(e.firstChild); }
  function show(e, on) { e.hidden = !on; }

  function eventEl(ev) {
    var d = el('div', 'ev');
    d.style.borderLeftColor = ev.color;
    // No time means all day, in every column.
    if (ev.time) d.appendChild(el('div', 'when', ev.time));
    d.appendChild(el('div', 'title', ev.title));
    return d;
  }

  function fits(list) { return list.scrollHeight <= list.clientHeight + 1; }

  // A word too long for a narrow column: shrink that title a little before letting it break.
  function squeeze(title) {
    title.style.overflowWrap = title.style.wordWrap = 'normal';
    title.style.width = 'calc(100% - 3px)';       // scrollWidth rounds, so measure with a little to spare
    for (var f = 1; f > .7 && title.scrollWidth > title.clientWidth; f -= .06) title.style.fontSize = 'calc(var(--e) * ' + f.toFixed(2) + ')';
    title.style.overflowWrap = title.style.wordWrap = title.style.width = '';
  }

  // Fill a day's list; if it's too long, drop entries and say how many. Finished ones go first,
  // earliest first, then the latest ones. Returns true if everything fitted.
  function fill(list, day) {
    empty(list);
    if (!day.events.length) {
      list.appendChild(el('div', 'none', day.known ? 'Nothing planned' : 'No data'));
      return fits(list);
    }
    var nodes = day.events.map(function (ev) { return list.appendChild(eventEl(ev)); });
    if (list.className.indexOf('dense') < 0) [].forEach.call(list.querySelectorAll('.title'), squeeze);
    var left = nodes.length, more = day.more, earlier = 0, i = 0, line = null;
    if (!more && fits(list)) return true;
    line = list.appendChild(el('div', 'more'));
    function label() {
      var s = [];
      if (earlier) s.push(earlier + ' earlier');
      if (more) s.push('+' + more + ' more');
      line.textContent = s.join(', ');
    }
    label();
    while (!fits(list) && left > 1) {
      while (i < nodes.length && !day.events[i].ended) i++;
      if (i < nodes.length - 1) { list.removeChild(nodes[i]); nodes[i] = null; i++; earlier++; }
      else {
        for (var j = nodes.length - 1; j >= 0 && !nodes[j]; j--) { /* find the last one left */ }
        list.removeChild(nodes[j]); nodes.length = j; more++;
      }
      left--;
      label();
    }
    return false;
  }

  // Try the looks in order, largest first, and keep the first at which every list fits whole;
  // else the last, with "+N more".
  function fillAll(lists, days, looks) {
    for (var s = 0; s < looks.length; s++) {
      var ok = true;
      for (var k = 0; k < lists.length; k++) {
        lists[k].className = 'list ' + looks[s][1];
        lists[k].style.setProperty('--e', 'calc(var(--u) * ' + looks[s][0] + ')');
        if (!fill(lists[k], days[k])) ok = false;
      }
      if (ok) return;
    }
  }

  function spark(box, values) {
    empty(box);
    if (!values || values.length < 2) return;
    var lo = Math.min.apply(null, values), hi = Math.max.apply(null, values), span = hi - lo || 1;
    var pts = values.map(function (v, i) {
      return (i * 300 / (values.length - 1)).toFixed(1) + ',' + (38 - (v - lo) / span * 36).toFixed(1);
    });
    box.innerHTML = '<svg viewBox="0 0 300 40" preserveAspectRatio="none" aria-hidden="true"><polyline points="' + pts.join(' ') + '"/></svg>';
  }

  function render(c) {
    $('weekday').textContent = c.date.weekday;
    $('date').textContent = c.date.label;

    var w = c.weather;
    show($('wx'), w);
    if (w) {
      var cur = w.now || w.day;
      $('wx-icon').innerHTML = icon(cur.icon);
      show($('temp'), w.now);
      $('temp').textContent = w.now ? w.now.temp + '\u00b0' : '';
      $('wx-text').textContent = w.asOf ? 'Weather ' + w.asOf : cur.text;
      empty($('wx-hilo'));
      if (w.day) {
        $('wx-hilo').appendChild(document.createTextNode('High '));
        $('wx-hilo').appendChild(el('b', '', w.day.hi + '\u00b0'));
        $('wx-hilo').appendChild(document.createTextNode('  Low '));
        $('wx-hilo').appendChild(el('b', '', w.day.lo + '\u00b0'));
      }
      $('wx-rain').textContent = w.day && w.day.pop !== null ? (w.day.icon === 'snow' ? 'Snow ' : 'Rain ') + w.day.pop + '%' : '';
      empty($('wx-sun'));
      if (w.sunrise && w.sunset) {
        $('wx-sun').innerHTML = icon('clear');
        $('wx-sun').appendChild(el('span', '', w.sunrise.replace(' AM', '') + ' \u2013 ' + w.sunset.replace(' PM', '')));
      }
    }

    show($('alert'), c.alerts.length);
    if (c.alerts.length) {
      var a = c.alerts[0];
      $('alert').textContent = a.title + (a.until ? ' until ' + a.until : '') + (c.alerts.length > 1 ? '  (+' + (c.alerts.length - 1) + ' more)' : '');
    }

    var st = c.stock;
    show($('stock'), st);
    if (st) {
      $('sym').textContent = st.symbol;
      $('price').textContent = st.price;
      empty($('chg'));
      if (st.dir !== null) {
        if (st.dir) $('chg').innerHTML = '<svg viewBox="0 0 10 10" aria-hidden="true"><path d="' + (st.dir > 0 ? 'M5 1l4.500 8h-9z' : 'M5 9L.5 1h9z') + '"/></svg>';
        $('chg').appendChild(el('span', '', st.dir ? st.change + ' (' + st.pct + ')' : 'no change'));
      }
      spark($('spark'), st.spark);
      empty($('bar'));
      $('bar').appendChild(el('div', '', 'Close'));
      $('bar').appendChild(el('div', '', st.date));
    }

    empty($('legend'));
    c.calendars.forEach(function (k) {
      var d = el('div', 'key'), i = el('i');
      i.style.backgroundColor = k.color;
      d.appendChild(i);
      d.appendChild(el('span', '', k.label));
      $('legend').appendChild(d);
    });
    $('notes').textContent = c.notes.join(' \u00b7 ');
    show($('notes'), c.notes.length);

    // Last, once everything else has its height.
    empty($('next'));
    var lists = [], next = c.days.slice(1);
    var wet = next.some(function (d) { return d.wx && d.wx.pop >= 20; });
    next.forEach(function (day) {
      var s = el('section', 'day');
      s.appendChild(el('h2', '', day.name + ' ' + day.num));
      var f = el('div', 'fc');
      if (day.wx) {
        f.innerHTML = icon(day.wx.icon);
        var t = el('div');
        t.appendChild(el('b', '', day.wx.hi + '\u00b0'));
        t.appendChild(el('div', '', day.wx.lo + '\u00b0'));
        f.appendChild(t);
      }
      s.appendChild(f);
      if (wet) s.appendChild(el('div', 'pop', day.wx && day.wx.pop >= 20 ? (day.wx.icon === 'snow' ? 'Snow ' : 'Rain ') + day.wx.pop + '%' : ''));
      s.appendChild(el('div', 'gap'));
      lists.push(s.appendChild(el('div', 'list')));
      $('next').appendChild(s);
    });
    fillAll([document.querySelector('#today .list')], [c.days[0]], [[7.6, ''], [6.6, ''], [5.8, ''], [5.2, ''], [5, 'dense'], [4.5, 'dense one']]);
    fillAll(lists, next, [[4.6, ''], [4, ''], [3.6, '']]);
  }

  var shown = '', content = null, servedLabel = '';
  var started = Date.now(), lastTry = 0, lastOk = 0, lastFlash = Date.now(), nextDay = 0, busy = false, refused = false;

  function status() {
    var late = Date.now() - lastOk > POLL + 10 * MIN;
    var text = '';
    if (refused) text = 'Access expired. Open the link with the token again.';
    else if (late) text = 'No connection.';
    if (!content) {
      if (text || lastTry) $('wait').textContent = text || 'Waiting for a connection\u2026';
      return;
    }
    if (text) text += ' Showing data from ' + servedLabel + '.';
    if ($('offline').textContent === text) return;
    $('offline').textContent = text;
    show($('offline'), text);
    render(content);                       // the lists have less or more room now
  }

  function poll() {
    if (busy) return;
    busy = true;
    lastTry = Date.now();
    var x = new XMLHttpRequest();
    x.open('GET', 'data');
    x.timeout = 30000;
    x.onload = function () {
      refused = x.status === 401;
      if (x.status !== 200) return;
      var d;
      try { d = JSON.parse(x.responseText); } catch (e) { return; }
      if (!d || d.v !== 1) return;
      // A new day's worth of leaks and a new version of this page: reload, but only while online.
      if (Date.now() - started > RELOAD) { location.reload(); return; }
      lastOk = Date.now();
      nextDay = lastOk + d.next_day_s * 1000 + 20000;
      servedLabel = d.served;
      var s = JSON.stringify(d.content);
      if (s !== shown) {
        shown = s;
        content = d.content;
        show($('wait'), false);
        render(content);
      }
    };
    x.onloadend = function () { busy = false; status(); };
    x.send();
  }

  // Full black, then full white, clears e-ink ghosting.
  function flash() {
    lastFlash = Date.now();
    var f = $('flash');
    f.className = 'black'; show(f, true);
    setTimeout(function () { f.className = 'white'; }, 900);
    setTimeout(function () { show(f, false); }, 1800);
  }

  // One slow tick compares clock times, so a tablet that slept catches up when it wakes.
  function tick() {
    var now = Date.now();
    if (now - lastTry >= (lastOk === 0 || lastOk < lastTry ? RETRY : POLL) || (nextDay && now >= nextDay && now - lastTry >= MIN)) poll();
    if (now - lastFlash >= FLASH) flash();
  }
  setInterval(tick, 30 * 1000);
  window.addEventListener('online', poll);
  document.addEventListener('visibilitychange', function () { if (!document.hidden) tick(); });
  var resizing;
  window.addEventListener('resize', function () {
    clearTimeout(resizing);
    resizing = setTimeout(function () { if (content) render(content); }, 300);
  });
  poll();
})();
</script>
</body>
</html>
`;
