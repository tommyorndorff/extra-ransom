/* There and Back Again: map and itinerary renderer, shared by both routes.
   Each page loads one stop list first (js/stops.js for the original route, js/stops-coastal.js for the coastal
   alternate), which sets window.TRIP; this file draws the itinerary cards, the stats and the map from it.
   Mileages are rough road estimates, not routed. Route lines pass through highway waypoints so they follow the
   real corridors, but they are still straight segments between towns. */
(function () {
  var T = window.TRIP;
  if (!T) return;
  var MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function d(s) { var p = s.split('-'); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2])); }
  function fmt(s) { var x = d(s); return MON[x.getUTCMonth()] + ' ' + x.getUTCDate(); }
  function range(s) {
    if (s.to === s.from) return fmt(s.from);
    var a = d(s.from), b = d(s.to);
    return a.getUTCMonth() === b.getUTCMonth() ? fmt(s.from) + '–' + b.getUTCDate() : fmt(s.from) + '–' + fmt(s.to);
  }

  var STOPS = T.stops;

  /* Highway waypoints so the route lines follow the corridors rather than cutting across. One gazetteer for both
     routes; a stop id of the same name takes precedence. */
  var HOME = [35.5951, -82.5515];
  var W = {
    memphis: [35.1495, -90.049], fsmith: [35.3859, -94.3985], clovis: [34.4048, -103.2052], elpaso: [31.7619, -106.485],
    lordsburg: [32.3503, -108.7084], desertc: [33.7428, -115.4],  phoenix: [33.4484, -112.074], cameron: [35.8767, -111.4163], williams: [35.2494, -112.191],
    needles: [34.8481, -114.6147], amboy: [34.5583, -115.7436], barstow: [34.8958, -117.0173], mojave: [35.0525, -118.1737], bakersfield: [35.3733, -119.0187], kramer: [34.9969, -117.5497],
    ridgecrest: [35.6225, -117.6709], bishop: [37.3615, -118.3951], bridgeport: [38.2563, -119.2308], carson: [39.1638, -119.7674],
    reno: [39.5296, -119.8138], weed: [41.4227, -122.3862], yreka: [41.7354, -122.6345], medford: [42.3265, -122.8756],
    cavejct: [42.1629, -123.6483], union: [42.8, -122.4], lapine: [43.67, -121.5], portland: [45.5152, -122.6784],
    randle: [46.53, -122.0], chehalis: [46.66, -122.96], olympia: [47.0379, -122.9007], sequim: [48.08, -123.1],
    burlington: [48.4732, -122.3302], newhalem: [48.6732, -121.248], washpass: [48.52, -120.65], okanogan: [48.36, -119.58],
    coulee: [47.96, -118.98], sandpoint: [48.2766, -116.5535], libby: [48.39, -115.55], kalispell: [48.192, -114.3168],
    polson: [47.69, -114.16], butte: [46.0, -112.53], bozeman: [45.677, -111.0429], bigsky: [45.28, -111.4],
    madison: [44.6443, -110.863], oldfaith: [44.4605, -110.8281], grant: [44.3951, -110.5669], rocksp: [41.5875, -109.2029],
    rawlins: [41.7911, -107.2387], fcollins: [40.5853, -105.0844], denver: [39.7392, -104.9903], limon: [39.2644, -103.692],
    salina: [38.8403, -97.6114], kc: [39.0997, -94.5786], evansville: [37.9716, -87.5711], bg: [36.9685, -86.4808],
    cookeville: [36.1628, -85.5016],
    /* added for the coastal alternate */
    paso: [35.6269, -120.691], atascadero: [35.4894, -120.6707], leevining: [37.9575, -119.1219], tiogapass: [37.9105, -119.2577],
    craneflat: [37.7537, -119.8013], oakdale: [37.7666, -120.8471], santanella: [37.0983, -121.0164], gilroy: [37.0058, -121.5683],
    prunedale: [36.776, -121.6697], sanjose: [37.3382, -121.8863], oakland: [37.8044, -122.2712], richmond: [37.9358, -122.3477],
    sanrafael: [37.9735, -122.5311], petaluma: [38.2324, -122.6367], santarosa: [38.4404, -122.7141], cloverdale: [38.8055, -123.0172],
    boonville: [39.0091, -123.3661], navarro: [39.19, -123.76], fortbragg: [39.4457, -123.8053], willits: [39.4096, -123.3556],
    leggett: [39.8657, -123.7139], garberville: [40.1, -123.794], myersflat: [40.264, -123.873], eureka: [40.8021, -124.1637],
    arcata: [40.8665, -124.0828], orick: [41.2868, -124.0592], klamath: [41.5265, -124.0384], brookings: [42.0526, -124.2839],
    goldbeach: [42.4073, -124.4218], portorford: [42.7457, -124.4973], coquille: [43.1773, -124.1873], roseburg: [43.2165, -123.3417],
    toketee: [43.26, -122.43], diamondlk: [43.17, -122.13], us97: [43.25, -121.8], bendtown: [44.0582, -121.3153],
    madras: [44.6335, -121.1295], govtcamp: [45.3026, -121.7541], snoqualmie: [47.4245, -121.4134], ellensburg: [46.9965, -120.5478],
    moseslake: [47.1301, -119.2781], ritzville: [47.1274, -118.3797], spokane: [47.6588, -117.426], lookout: [47.4577, -115.6968],
    superior: [47.1916, -114.8918], norris: [45.5755, -111.6936], ennis: [45.3491, -111.7319], hebgen: [44.83, -111.33],
    targhee: [44.68, -111.27], islandpark: [44.42, -111.37], ashton: [44.0716, -111.4482], rexburg: [43.826, -111.7897],
    idahofalls: [43.4917, -112.0339], alpine: [43.17, -111.0236], hoback: [43.32, -110.73], glasgow: [36.9959, -85.9119],
    somerset: [37.092, -84.6041], london: [37.129, -84.0833], knoxville: [35.9606, -83.9207], livingston: [45.6624, -110.5611],
    billings: [45.7833, -108.5007], sheridan: [44.7972, -106.9562], gillette: [44.2911, -105.5022], rapidcity: [44.0805, -103.231],
    chamberlain: [43.8108, -99.3307], siouxfalls: [43.5446, -96.7311], omaha: [41.2565, -95.9345], stjoseph: [39.7675, -94.8467],
    stlouis: [38.627, -90.1994], mtvernon: [38.3173, -88.9031], paducah: [37.0834, -88.6]
  };
  var byId = {};
  STOPS.forEach(function (s) { byId[s.id] = s.ll; });
  function ll(k) {
    var p = byId[k] || W[k] || (k === 'home' ? HOME : null);
    if (!p && window.console) console.warn('cross-country: no point for "' + k + '"');
    return p;
  }
  function path(keys) { return keys.map(ll).filter(Boolean); }

  var out = [], back = [];
  STOPS.forEach(function (s) { (s.leg === 'out' ? out : back).push(s); });
  var first = STOPS[0], last = STOPS[STOPS.length - 1], turn = out[out.length - 1];
  var sum = function (a) { return a.reduce(function (t, s) { return t + s.mi; }, 0); };
  var totOut = sum(out), totBack = sum(back) + T.homeMi;
  var parkSet = {};
  STOPS.forEach(function (s) { (s.parks || []).forEach(function (p) { if (/\bNP\b/.test(p)) parkSet[p.replace(/ \(day trips?\)/, '')] = 1; }); });

  /* ---- itinerary list ---- */
  function nights(s) { return Math.round((d(s.to) - d(s.from)) / 864e5); }
  function legHtml(s, i) {
    var h = '<li class="leg ' + s.type + '" id="s-' + s.id + '"><span class="num" aria-hidden="true">' + (i + 1) + '</span>' +
      '<div class="head"><button type="button" data-id="' + s.id + '" title="Show on the map">' + s.name + '</button>' +
      '<span class="when">' + range(s) + ' · ' + nights(s) + (nights(s) === 1 ? ' night' : ' nights') + ' · about ' + s.mi + ' mi in</span></div>';
    if (s.parks) h += '<div>' + s.parks.map(function (p) { return '<span class="badge">' + p + '</span>'; }).join('') + '</div>';
    if (s.fish) h += '<p><span class="lbl">Fish</span>' + s.fish + '</p>';
    if (s.hike) h += '<p><span class="lbl">Hike</span>' + s.hike + '</p>';
    if (s.note) h += '<p><span class="lbl">Notes</span>' + s.note + '</p>';
    return h + '</li>';
  }
  var idx = 0, html = '<h3>West: western NC to Seattle, ' + fmt(first.from) + ' – ' + fmt(turn.to) + '</h3><ol class="legs" style="counter-reset:none">';
  out.forEach(function (s) { html += legHtml(s, idx++); });
  html += '</ol><h3>East: Seattle to western NC, ' + fmt(turn.to) + ' – ' + fmt(last.to) + '</h3><ol class="legs">';
  back.forEach(function (s) { html += legHtml(s, idx++); });
  html += '</ol><p class="tot">About ' + (totOut + totBack).toLocaleString('en-US') + ' towed miles in all (' + totOut.toLocaleString('en-US') + ' west, ' +
    totBack.toLocaleString('en-US') + ' east, including the last ' + T.homeMi + ' from ' + T.homeFrom + ' to home), before the unhitched day trips.</p>';
  var host = document.getElementById('legs');
  if (host) host.innerHTML = html;

  var stat = document.getElementById('stat-miles');
  if (stat) stat.textContent = (Math.round((totOut + totBack) / 100) * 100).toLocaleString('en-US');
  var statPk = document.getElementById('stat-parks');
  if (statPk) statPk.textContent = Object.keys(parkSet).length;

  /* ---- map ---- */
  var el = document.getElementById('map');
  if (!el || typeof L === 'undefined') return;
  var map = L.map(el, { scrollWheelZoom: false });
  L.tileLayer('https://{s}.tile.opentopomap.org/{z}/{x}/{y}.png', {
    maxZoom: 15,
    attribution: 'Map data © <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a> contributors, SRTM | Style © <a href="https://opentopomap.org">OpenTopoMap</a> (CC-BY-SA)'
  }).addTo(map);

  L.polyline(path(T.out), { color: '#0d5c3e', weight: 4, opacity: .95 }).addTo(map);
  L.polyline(path(T.back), { color: '#b3281d', weight: 4, opacity: .9, dashArray: '9 8' }).addTo(map);

  var markers = {}, order = {};
  function pin(label, cls, pos, title, popup) {
    var icon = L.divIcon({ className: '', html: '<div class="pin ' + cls + '">' + label + '</div>', iconSize: null, iconAnchor: [14, 13] });
    var m = L.marker(pos, { icon: icon, title: title, keyboard: true });
    m.bindPopup(popup);
    return m;
  }
  pin('H', 'home', HOME, 'Home, western NC', '<strong>Home, western NC</strong><br>Leave ' + fmt(first.from) + ', back ' + fmt(last.to) + '.').addTo(map);
  STOPS.forEach(function (s, i) {
    var body = '<strong>' + (i + 1) + '. ' + s.name + '</strong><br>' + range(s) + ' · ' + nights(s) + ' night' + (nights(s) === 1 ? '' : 's') +
      (s.parks ? '<br>' + s.parks.join(', ') : '') + (s.fish ? '<br><em>Fish:</em> ' + s.fish : '');
    var m = pin(String(i + 1), s.type === 'move' ? '' : s.type, s.ll, s.name, body);
    m.addTo(map);
    markers[s.id] = m; order[s.id] = s;
  });

  var views = { all: L.latLngBounds(path(T.out.concat(T.back))), west: L.latLngBounds(path(T.out)), east: L.latLngBounds(path(T.back)) };
  Object.keys(T.views || {}).forEach(function (k) { views[k] = L.latLngBounds(path(T.views[k])); });
  var buttons = document.querySelectorAll('.views button');
  function show(v) {
    map.fitBounds(views[v], { padding: [44, 44] });
    Array.prototype.forEach.call(buttons, function (b) { b.setAttribute('aria-pressed', String(b.getAttribute('data-view') === v)); });
  }
  Array.prototype.forEach.call(buttons, function (b) { b.addEventListener('click', function () { show(b.getAttribute('data-view')); }); });
  show('all');

  var list = document.getElementById('legs');
  if (list) list.addEventListener('click', function (e) {
    var b = e.target.closest && e.target.closest('button[data-id]');
    if (!b) return;
    var s = order[b.getAttribute('data-id')];
    document.getElementById('map-section').scrollIntoView({ behavior: 'smooth' });
    map.setView(s.ll, 9);
    markers[s.id].openPopup();
  });
  el.addEventListener('click', function () { map.scrollWheelZoom.enable(); });
  el.addEventListener('mouseleave', function () { map.scrollWheelZoom.disable(); });
})();
