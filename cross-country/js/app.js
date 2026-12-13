/* Across and Back: map and itinerary, rendered from one list of stops.
   Mileages are rough road estimates, not routed. Route lines pass through highway waypoints so they follow the
   real corridors, but they are still straight segments between towns. */
(function () {
  var V = ' <span class="v">VERIFY</span>';
  var MON = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec'];
  function d(s) { var p = s.split('-'); return new Date(Date.UTC(+p[0], +p[1] - 1, +p[2])); }
  function fmt(s) { var x = d(s); return MON[x.getUTCMonth()] + ' ' + x.getUTCDate(); }
  function range(s) {
    if (s.to === s.from) return fmt(s.from);
    var a = d(s.from), b = d(s.to);
    return a.getUTCMonth() === b.getUTCMonth() ? fmt(s.from) + '–' + b.getUTCDate() : fmt(s.from) + '–' + fmt(s.to);
  }

  /* type: park = a national park is the reason for the stop; fish = a fishery is; move = mostly a night on the road. */
  var STOPS = [
    { id: 'nash', name: 'Nashville, TN', leg: 'out', type: 'move', from: '2027-05-25', to: '2027-05-26', mi: 295, ll: [36.1627, -86.7816],
      note: 'I-40 west through the Pigeon River gorge. An easy first day: check the hitch, tyres and brakes at the first fuel stop.' },
    { id: 'lr', name: 'Little Rock, AR', leg: 'out', type: 'move', from: '2027-05-26', to: '2027-05-27', mi: 350, ll: [34.7465, -92.2896],
      note: 'Optional, not in the dates: two extra days north to the White and Norfork tailwaters at Cotter and Mountain Home, about 160 mi off I-40 each way. Fishing there follows the dam generation schedule' + V + '.' },
    { id: 'okc', name: 'Oklahoma City, OK', leg: 'out', type: 'move', from: '2027-05-27', to: '2027-05-28', mi: 340, ll: [35.4676, -97.5164],
      note: 'The last night before the Texas panhandle. Check the wind and severe-weather outlook each morning from here to Carlsbad.' },
    { id: 'ama', name: 'Amarillo, TX', leg: 'out', type: 'move', from: '2027-05-28', to: '2027-05-29', mi: 260, ll: [35.222, -101.8313],
      note: 'I-40 turns west for Albuquerque and the Continental Divide at about 7,300 ft. We turn southwest instead (US-60/84 to Clovis, US-70 to Roswell), which keeps the crossing below about 5,400 ft (Guadalupe Pass on US-62/180 is the high point, and Texas Canyon on I-10 is about 5,000 ft). No pass likely to close in late May; the cost is wind and hail.' },
    { id: 'ros', name: 'Roswell, NM', leg: 'out', type: 'move', from: '2027-05-29', to: '2027-05-30', mi: 220, ll: [33.3943, -104.523],
      note: 'A flat, easy night to be fresh for the caverns.' },
    { id: 'carl', name: 'Carlsbad, NM', leg: 'out', type: 'park', from: '2027-05-30', to: '2027-06-02', mi: 75, ll: [32.4207, -104.2288],
      parks: ['Carlsbad Caverns NP', 'Guadalupe Mountains NP'],
      note: 'Timed cave tickets are strongly recommended, and the evening bat-flight program usually starts around Memorial Day weekend' + V + '. Carlsbad Caverns has no campground. Guadalupe Mountains has a paved RV lot at Pine Springs for rigs under 55 ft, with no hookups, right at the Guadalupe Peak trailhead' + V + '; otherwise base in Carlsbad or Whites City.',
      hike: 'Guadalupe Peak, 8,751 ft, the high point of Texas: about 8.4 mi round trip and 3,000 ft of climbing. Start at dawn; it is already hot by early June.' },
    { id: 'lc', name: 'Las Cruces, NM', leg: 'out', type: 'park', from: '2027-06-02', to: '2027-06-04', mi: 210, ll: [32.3199, -106.7637],
      parks: ['White Sands NP'],
      note: 'White Sands has no RV camping. It is about an hour east over San Agustin Pass, so unhitch for the day. Go midweek, on Jun 7, and be there for sunrise or sunset.',
      hike: 'The Organ Mountains at Dripping Springs, in the evening.' },
    { id: 'tuc', name: 'Tucson, AZ', leg: 'out', type: 'park', from: '2027-06-04', to: '2027-06-06', mi: 275, ll: [32.2226, -110.9747],
      parks: ['Saguaro NP'],
      note: 'Neither Saguaro unit has an RV campground, so stay at a private park. Highs are 100 °F or more: both units at sunrise.',
      hike: 'Mount Lemmon (about 9,100 ft and far cooler than the valley), by truck only: the Catalina Highway is steep. Marshall Gulch is the easy loop.' },
    { id: 'bly', name: 'Blythe, CA', leg: 'out', type: 'move', from: '2027-06-06', to: '2027-06-07', mi: 270, ll: [33.6103, -114.5969],
      note: 'I-10 west through Phoenix and the low desert. Long, flat and hot: start at dawn and run the air conditioning on shore power at night.' },
    { id: 'jt', name: 'Twentynine Palms, CA (Joshua Tree)', leg: 'out', type: 'park', from: '2027-06-07', to: '2027-06-10', mi: 120, ll: [34.1356, -116.0542],
      parks: ['Joshua Tree NP'],
      note: 'No hookups inside the park, and most sites are well under 42 ft' + V + '. Stay in Twentynine Palms or Yucca Valley and drive in. Mid-June highs are near 100 °F.',
      hike: 'Ryan Mountain (3 mi, 1,000 ft), and Hidden Valley, all started by 7 a.m.' },
    { id: 'paso', name: 'Paso Robles, CA (Big Sur)', leg: 'out', type: 'park', from: '2027-06-10', to: '2027-06-13', mi: 330, ll: [35.6269, -120.691],
      fish: 'None planned.',
      hike: 'The Big Sur coast by truck: Pfeiffer Falls and Ewoldsen Trail in Julia Pfeiffer Burns State Park, McWay Falls, Partington Cove and the Cambria and San Simeon elephant seals. About 70 miles each way on Highway 1.',
      note: 'The trailer stays here. Highway 1 has no Caltrans length ban that I found, but Big Sur campgrounds cap at about 22 to 32 ft and the road is narrow with no shoulder, so this is a truck-only day trip' + V + '. Highway 1 slides and closures are frequent, so check Caltrans QuickMap the day before. Do not take the narrow Nacimiento-Fergusson road.' },
    { id: 'lp', name: 'Lone Pine, CA', leg: 'out', type: 'move', from: '2027-06-13', to: '2027-06-14', mi: 330, ll: [36.6061, -118.0629],
      note: 'CA-58 east over Tehachapi, then US-395 north under the east face of the Sierra. A long day. Alabama Hills at sunset. The Whitney Portal road is for the truck alone.' },
    { id: 'mam', name: 'Mammoth Lakes, CA', leg: 'out', type: 'fish', from: '2027-06-14', to: '2027-06-21', mi: 110, ll: [37.6485, -118.9721],
      parks: ['Yosemite NP (day trips)'],
      fish: 'A guided day on the Upper Owens River with Michael Peters of Longbranch Flyfishing: seven hours, lunch included, for one or two anglers. Won at auction; the voucher expires Aug 3, 2027, so it must be used on this stop. Contact him early to fix the date. Gratuity is not included. Otherwise Hot Creek, Convict Lake and Crowley Lake. June runoff is high on the freestones, so the spring-fed water carries the week' + V + '.',
      hike: 'The Lakes Basin loops, Devils Postpile and Rainbow Falls, and Mono Lake. Tuolumne Meadows and Cathedral Lakes if Tioga Road is open. Both can hold snow in mid-June.',
      note: 'The longest stay: seven nights at 7,900 ft, with nights in the 30s °F. Yosemite is a truck-only day over Tioga Pass. This is a snow-watch stop, see below.' },
    { id: 'sus', name: 'Susanville, CA', leg: 'out', type: 'move', from: '2027-06-21', to: '2027-06-22', mi: 255, ll: [40.4163, -120.653],
      note: 'An overnight on US-395 north through Reno, with no fishing planned.' },
    { id: 'hat', name: 'Hat Creek and Burney, CA', leg: 'out', type: 'fish', from: '2027-06-22', to: '2027-06-25', mi: 80, ll: [40.88, -121.55],
      parks: ['Lassen Volcanic NP'],
      fish: 'Hat Creek and the Pit River for wading, and Fall River, which is mostly private water fished from a boat' + V + '. Wild trout on some of the most technical spring-creek water in California.',
      hike: 'Lassen Peak (about 5 mi, 2,000 ft) and Bumpass Hell. The park road can hold snow into early summer' + V + '; truck only.',
      note: 'Burney Falls State Park is a short drive.' },
    { id: 'shas', name: 'McCloud and Mount Shasta, CA', leg: 'out', type: 'fish', from: '2027-06-25', to: '2027-06-27', mi: 55, ll: [41.2557, -122.1342],
      fish: 'The McCloud River and the Upper Sacramento at Dunsmuir.',
      hike: 'Castle Crags, or Heart Lake on Mount Shasta.' },
    { id: 'gp', name: 'Grants Pass, OR', leg: 'out', type: 'fish', from: '2027-06-27', to: '2027-06-28', mi: 150, ll: [42.439, -123.3284],
      fish: 'An evening on the Rogue.',
      note: 'I-5 over Siskiyou Summit, about 4,300 ft.' },
    { id: 'red', name: 'Crescent City, CA (Redwoods)', leg: 'out', type: 'park', from: '2027-06-28', to: '2027-07-04', mi: 85, ll: [41.7558, -124.2026],
      parks: ['Redwood NP and State Parks'],
      note: 'US-199 from Grants Pass is a narrow mountain road: check Caltrans guidance for a 42 ft combination' + V + '. The state-park campgrounds are mostly shorter than that' + V + ', so use a private RV park in Crescent City or Klamath. Six nights, with the Fourth of July in the stay: book early.',
      fish: 'The Klamath River, 20 miles south at Klamath, and the Smith River. Early July is ahead of the fall run: summer steelhead are few, and the half-pounders usually arrive from about mid-August' + V + '. Treat it as a scouting day, with a guide or a local shop for current water.',
      hike: 'Stout Grove, the Boy Scout Tree Trail, Fern Canyon and Tall Trees Grove. Fern Canyon and Tall Trees need permits in summer' + V + '.' },
    { id: 'rogue', name: 'Upper Rogue River, OR (Shady Cove)', leg: 'out', type: 'fish', from: '2027-07-04', to: '2027-07-06', mi: 160, ll: [42.6118, -122.8137],
      fish: 'The Rogue below Lost Creek Dam, cold and clear all summer: summer steelhead start to show from about June and the fishing builds through the season' + V + '. Swing a fly or nymph the runs.',
      hike: 'The Rogue Gorge and Takelma Gorge trails, Mill Creek Falls and the Natural Bridge near Union Creek; Mount McLoughlin (about 9,500 ft) if the snow has gone' + V + '.',
      note: 'Replaces Crater Lake, the biggest snow gamble in early July. OR-62 runs toward the park, about 30 miles from Union Creek, so a half-day look at the rim is possible by truck if the road is clear' + V + '. Private RV parks at Shady Cove and Prospect.' },
    { id: 'bend', name: 'Sisters, OR (Bend area)', leg: 'out', type: 'fish', from: '2027-07-06', to: '2027-07-11', mi: 190, ll: [44.0582, -121.3153],
      fish: 'The Metolius at Camp Sherman, the Deschutes, Fall River and the Crooked River below Prineville.',
      hike: 'Smith Rock summit trail, Tumalo Falls and the Three Sisters foothills.',
      note: 'Base in Sisters, 20 miles from Bend and close to Camp Sherman. A familiar place, so five nights are for slow days and the Metolius rather than sightseeing.' },
    { id: 'rain', name: 'Packwood, WA (Mount Rainier)', leg: 'out', type: 'park', from: '2027-07-11', to: '2027-07-14', mi: 330, ll: [46.6034, -121.6709],
      parks: ['Mount Rainier NP'],
      note: 'A long day over US-26 and I-5. Snow-watch stop: trails above about 5,000 ft can hold snow into mid-July. Cougar Rock Campground tops out around 35 ft' + V + ', so stay in Packwood or Ashford.',
      hike: 'The Skyline Trail from Paradise and the Naches Peak loop, if the snow has gone.' },
    { id: 'oly', name: 'Port Angeles, WA (Olympic)', leg: 'out', type: 'park', from: '2027-07-14', to: '2027-07-18', mi: 195, ll: [48.1181, -123.4307],
      parks: ['Olympic NP'],
      fish: 'Summer steelhead and sea-run cutthroat on the Sol Duc and Bogachiel. Rules and closures change by the season' + V + '.',
      hike: 'Hurricane Ridge meadows, the Hoh River Trail, Sol Duc Falls and Ruby Beach.',
      note: 'The Hoh and Fairholme campgrounds are for short rigs only' + V + '. Stay in Port Angeles or Sequim and unhitch.' },
    { id: 'sea', name: 'Seattle, WA', leg: 'out', type: 'move', from: '2027-07-18', to: '2027-07-24', mi: 80, ll: [47.6062, -122.3321],
      fish: 'The Yakima River canyon near Ellensburg, two hours east.',
      hike: 'Mount Si, Rattlesnake Ledge or the Snoqualmie Pass lakes.',
      note: 'The flexible block: six nights to rest, service the Airstream and wait out smoke or snow. The Edmonds-Kingston ferry takes a rig this long, priced by length' + V + '; the alternative is around through Olympia.' },

    { id: 'nca', name: 'Marblemount, WA (North Cascades)', leg: 'back', type: 'park', from: '2027-07-24', to: '2027-07-27', mi: 110, ll: [48.529, -121.4423],
      parks: ['North Cascades NP'],
      hike: 'The Maple Pass loop at Rainy Pass. Cascade Pass can hold snow into July' + V + '.',
      note: 'SR-20 east, the North Cascades Highway. Newhalem Creek takes rigs to about 50 ft (check the site) and Colonial Creek is 25 ft at most' + V + '.' },
    { id: 'win', name: 'Winthrop, WA (Methow Valley)', leg: 'back', type: 'fish', from: '2027-07-27', to: '2027-08-02', mi: 90, ll: [48.477, -120.1862],
      fish: 'The Methow and Twisp rivers: rainbow and cutthroat, with selective-gear rules in places' + V + '. Six nights leave time to learn the water and to fish early and late.',
      hike: 'Maple Pass loop (about 7 mi) and Cutthroat Pass on the PCT from the North Cascades Highway; Hart\'s Pass road is steep gravel, so truck only, and can hold snow into July' + V + '.',
      note: 'Over Rainy and Washington passes (4,875 and 5,477 ft) with long grades both ways. Fuel before the climb.' },
    { id: 'spo', name: 'Spokane, WA', leg: 'back', type: 'move', from: '2027-08-02', to: '2027-08-03', mi: 185, ll: [47.6588, -117.426],
      fish: 'Redband trout in the Spokane River' + V + '.',
      note: 'Across the Okanogan and the Grand Coulee country. A transit night.' },
    { id: 'glac', name: 'West Glacier, MT', leg: 'back', type: 'park', from: '2027-08-03', to: '2027-08-08', mi: 290, ll: [48.4951, -113.9806],
      parks: ['Glacier NP'],
      fish: 'The Flathead River forks. Bull trout must be released.',
      hike: 'The Highline Trail and Hidden Lake at Logan Pass, Grinnell Glacier at Many Glacier, Avalanche Lake.',
      note: 'The Going-to-the-Sun Road bars vehicles over 21 ft long, 8 ft wide or 10 ft high between Avalanche and Rising Sun. A long crew-cab truck may not qualify even unhitched, so plan on the shuttle, which needed an advance ticket on recreation.gov in 2026' + V + '. Check the 2027 rules.' },
    { id: 'mso', name: 'Missoula, MT', leg: 'back', type: 'fish', from: '2027-08-08', to: '2027-08-10', mi: 150, ll: [46.8721, -113.994],
      fish: 'The Clark Fork, the Blackfoot, Rock Creek and the Bitterroot.',
      note: 'August is low and warm. Montana can close rivers after 2 p.m. when temperatures climb ("hoot-owl" closures): fish early.' },
    { id: 'liv', name: 'Livingston, MT', leg: 'back', type: 'fish', from: '2027-08-10', to: '2027-08-12', mi: 215, ll: [45.6624, -110.5611],
      fish: 'The Paradise Valley spring creeks (Armstrong, DePuy, Nelson: fee access' + V + ') and the Yellowstone River.' },
    { id: 'wys', name: 'West Yellowstone, MT', leg: 'back', type: 'park', from: '2027-08-12', to: '2027-08-17', mi: 130, ll: [44.6621, -111.1041],
      parks: ['Yellowstone NP'],
      fish: 'Slough Creek, the Lamar, Soda Butte and the Gardner, fished early. In hot recent summers the park has closed the Madison, Gibbon and Firehole outright from mid-July into late August, with 2 p.m. closures on every river' + V + '. Park fishing permit required; felt soles are banned.',
      hike: 'Mount Washburn, Fairy Falls and the Lone Star Geyser trail.',
      note: 'Madison Campground tops out at 40 ft counting the tow vehicle, so it is too short; the private parks in West Yellowstone have full hookups' + V + '.' },
    { id: 'tet', name: 'Colter Bay, WY (Grand Teton)', leg: 'back', type: 'park', from: '2027-08-17', to: '2027-08-20', mi: 90, ll: [43.9038, -110.6355],
      parks: ['Grand Teton NP'],
      fish: 'The Snake River for fine-spotted cutthroat, and Buffalo Fork. A Wyoming licence, not Montana.',
      hike: 'Cascade Canyon to Lake Solitude, by the Jenny Lake boat.',
      note: 'Colter Bay RV Park has full hookups' + V + '.' },
    { id: 'pin', name: 'Pinedale, WY', leg: 'back', type: 'fish', from: '2027-08-20', to: '2027-08-22', mi: 110, ll: [42.8666, -109.8607],
      fish: 'The Green River, the New Fork and Fremont Lake.',
      hike: 'Green River Lakes and Squaretop in the Wind River Range. The road in is dirt: truck only.' },
    { id: 'lar', name: 'Laramie, WY', leg: 'back', type: 'move', from: '2027-08-22', to: '2027-08-23', mi: 330, ll: [41.3114, -105.5911],
      note: 'The longest day, about six hours, via Rock Springs and I-80 across the Continental Divide basin. Wind on Elk Mountain and at Arlington.' },
    { id: 'colby', name: 'Colby, KS', leg: 'back', type: 'move', from: '2027-08-23', to: '2027-08-24', mi: 360, ll: [39.3958, -101.0524],
      note: 'I-70 across the plains.' },
    { id: 'topeka', name: 'Topeka, KS', leg: 'back', type: 'move', from: '2027-08-24', to: '2027-08-25', mi: 330, ll: [39.0473, -95.6752],
      note: 'A transit night.' },
    { id: 'stl', name: 'East of St. Louis, IL (pass-through)', leg: 'back', type: 'move', from: '2027-08-25', to: '2027-08-26', mi: 315, ll: [38.74, -90.0],
      note: 'A night across the river with no city visit: the Gateway Arch is skipped. Optional and not preferred; any I-70 or I-64 town that splits the day works.' },
    { id: 'maca', name: 'Cave City, KY (Mammoth Cave)', leg: 'back', type: 'park', from: '2027-08-26', to: '2027-08-27', mi: 300, ll: [37.137, -85.9569],
      parks: ['Mammoth Cave NP'],
      note: 'Optional. As scheduled this is a transit night. To do a cave tour, add a second night here, which means giving back a night elsewhere on the return. Tours sell out, so book early if you do. Private RV parks in and around Cave City.' },
    { id: 'knox', name: 'Knoxville, TN', leg: 'back', type: 'move', from: '2027-08-27', to: '2027-08-28', mi: 280, ll: [35.9606, -83.9207],
      note: 'Through Nashville and east on I-40. Stay near the interstate.' }
  ];

  /* Highway waypoints so the route lines follow the corridors rather than cutting across. */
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
    cookeville: [36.1628, -85.5016]
  };
  var byId = {};
  STOPS.forEach(function (s) { byId[s.id] = s.ll; });
  function ll(k) { return byId[k] || W[k] || (k === 'home' ? HOME : null); }
  function path(keys) { return keys.map(ll); }

  var OUT = ['home', 'nash', 'memphis', 'lr', 'fsmith', 'okc', 'ama', 'clovis', 'ros', 'carl', 'elpaso', 'lc', 'lordsburg', 'tuc', 'phoenix', 'bly', 'desertc', 'jt', 'barstow', 'kramer', 'mojave', 'bakersfield', 'paso', 'bakersfield', 'mojave', 'ridgecrest', 'lp', 'bishop', 'mam',
    'bridgeport', 'carson', 'reno', 'sus', 'hat', 'shas', 'weed', 'yreka', 'medford', 'gp', 'cavejct', 'red', 'cavejct', 'gp', 'medford', 'rogue', 'union',
    'lapine', 'bend', 'portland', 'chehalis', 'randle', 'rain', 'randle', 'chehalis', 'olympia', 'sequim', 'oly', 'sea'];
  var BACK = ['sea', 'burlington', 'nca', 'newhalem', 'washpass', 'win', 'okanogan', 'coulee', 'spo', 'sandpoint', 'libby', 'kalispell', 'glac',
    'polson', 'mso', 'butte', 'bozeman', 'liv', 'bozeman', 'bigsky', 'wys', 'madison', 'oldfaith', 'grant', 'tet', 'pin', 'rocksp', 'lar', 'fcollins', 'denver', 'limon', 'colby', 'salina', 'topeka', 'kc', 'stl', 'evansville', 'maca', 'bg', 'nash', 'cookeville', 'knox', 'home'];

  var out = [], back = [];
  STOPS.forEach(function (s) { (s.leg === 'out' ? out : back).push(s); });
  var sum = function (a) { return a.reduce(function (t, s) { return t + s.mi; }, 0); };
  var totOut = sum(out), totBack = sum(back) + 115; /* Knoxville to home */
  var parkSet = {};
  STOPS.forEach(function (s) { (s.parks || []).forEach(function (p) { parkSet[p.replace(/ \(day trips\)/, '')] = 1; }); });

  /* ---- itinerary list ---- */
  function nights(s) { return Math.round((d(s.to) - d(s.from)) / 864e5); }
  function esc(t) { return t; }
  function legHtml(s, i) {
    var h = '<li class="leg ' + s.type + '" id="s-' + s.id + '"><span class="num" aria-hidden="true">' + (i + 1) + '</span>' +
      '<div class="head"><button type="button" data-id="' + s.id + '" title="Show on the map">' + s.name + '</button>' +
      '<span class="when">' + range(s) + ' · ' + nights(s) + (nights(s) === 1 ? ' night' : ' nights') + ' · about ' + s.mi + ' mi in</span></div>';
    if (s.parks) h += '<div>' + s.parks.map(function (p) { return '<span class="badge">' + p + '</span>'; }).join('') + '</div>';
    if (s.fish) h += '<p><span class="lbl">Fish</span>' + esc(s.fish) + '</p>';
    if (s.hike) h += '<p><span class="lbl">Hike</span>' + esc(s.hike) + '</p>';
    if (s.note) h += '<p><span class="lbl">Notes</span>' + esc(s.note) + '</p>';
    return h + '</li>';
  }
  var idx = 0, html = '<h3>West: western NC to Seattle, May 25 – Jul 24</h3><ol class="legs" style="counter-reset:none">';
  out.forEach(function (s) { html += legHtml(s, idx++); });
  html += '</ol><h3>East: Seattle to western NC, Jul 24 – Aug 28</h3><ol class="legs">';
  back.forEach(function (s) { html += legHtml(s, idx++); });
  html += '</ol><p class="tot">About ' + (totOut + totBack).toLocaleString('en-US') + ' towed miles in all (' + totOut.toLocaleString('en-US') + ' west, ' +
    totBack.toLocaleString('en-US') + ' east, including the last 115 from Knoxville to home), before the unhitched day trips.</p>';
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

  var lineOut = L.polyline(path(OUT), { color: '#0d5c3e', weight: 4, opacity: .95 }).addTo(map);
  var lineBack = L.polyline(path(BACK), { color: '#b3281d', weight: 4, opacity: .9, dashArray: '9 8' }).addTo(map);

  var markers = {}, order = {};
  function pin(label, cls, pos, title, popup, minZoom) {
    var icon = L.divIcon({ className: '', html: '<div class="pin ' + cls + '">' + label + '</div>', iconSize: null, iconAnchor: [14, 13] });
    var m = L.marker(pos, { icon: icon, title: title, keyboard: true });
    m.bindPopup(popup);
    return m;
  }
  pin('H', 'home', HOME, 'Home, western NC', '<strong>Home, western NC</strong><br>Leave May 25, back Aug 28.').addTo(map);
  STOPS.forEach(function (s, i) {
    var body = '<strong>' + (i + 1) + '. ' + s.name + '</strong><br>' + range(s) + ' · ' + nights(s) + ' night' + (nights(s) === 1 ? '' : 's') +
      (s.parks ? '<br>' + s.parks.join(', ') : '') + (s.fish ? '<br><em>Fish:</em> ' + s.fish : '');
    var m = pin(String(i + 1), s.type === 'move' ? '' : s.type, s.ll, s.name, body);
    m.addTo(map);
    markers[s.id] = m; order[s.id] = s;
  });

  var views = {
    all: L.latLngBounds(path(OUT.concat(BACK))),
    west: L.latLngBounds(path(OUT)),
    east: L.latLngBounds(path(BACK)),
    sw: L.latLngBounds(path(['nash', 'ama', 'carl', 'lc', 'tuc', 'bly', 'jt', 'paso', 'lp'])),
    pnw: L.latLngBounds(path(['mam', 'paso', 'sus', 'hat', 'red', 'rogue', 'bend', 'rain', 'oly', 'sea', 'nca'])),
    rockies: L.latLngBounds(path(['win', 'spo', 'glac', 'mso', 'liv', 'wys', 'tet', 'pin', 'lar']))
  };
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
