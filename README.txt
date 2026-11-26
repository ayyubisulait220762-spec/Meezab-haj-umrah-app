VERSION 67 (27 Nov 2026) - Full test round: rotating logo now 2 light images (no video, logo-spin.mp4 removed; new logo-centre.webp + logo-ring.webp) so the opening screen is smooth; lite mode on weak phones (heavy glow/shine effects pause, good phones keep all); works on older phones (iOS 12+, Chrome 64+); Install button fades while scrolling and no longer covers buttons. Cache meezab-v68.

VERSION 66 (26 Nov 2026) - Rotating Meezab logo (outer ring turns): big on the opening screen, small in the Home header and on the Contact card. New file logo-spin.mp4 (420 KB). Still logo shows on slow data/offline. Cache meezab-v67.

VERSION 65 (19 Nov 2026) - Hujjaj reviews: play button on own videos moved to bottom-right like the Instagram tiles. Cache meezab-v66.

VERSION 64 (19 Nov 2026) - Videos & Feedback: Hujjaj reviews tiles all the same size (no big first tile); odd last tile centred. Cache meezab-v65.

VERSION 63 (19 Nov 2026) - Basic security setting (Content-Security-Policy) in index.html: the app may only load from / talk to listed sites
(Google Sheet, YouTube, currency rates, jsDelivr, own files). RULE: a feature that uses a NEW website must add it to that list (see the note above it in index.html). Cache meezab-v64.

VERSION 62 (19 Nov 2026) - Live from Makkah finds the current live video by itself (Sheet 6.10 checks YouTube every 20 min). Built-in video stays as backup. Cache meezab-v63.

VERSION 61 (19 Nov 2026) - Live tile backup card: removed the duplicate "Open in YouTube" link at the bottom (gold button stays). Cache meezab-v62.

VERSION 59 (19 Nov 2026) - Live tile: "Skip ad" now works (taps reach YouTube), the player is never restarted while an ad plays. Cache meezab-v60.

VERSION 58 (19 Nov 2026) - Live from Makkah now plays the exact live video IsJTAdC3-Jw (Saudi Qur'an TV "Makkah Live") first,
then the channel live, then the "Watch live on YouTube" card. YouTube buttons open that video. Cache meezab-v59.

VERSION 57 (19 Nov 2026) - Live from Makkah: if YouTube refuses the in-app player ("This video is unavailable"),
the tile shows the Kaaba photo with "Watch live on YouTube" + "Try again". Cache meezab-v58.

MEEZAB E RAHEMAT APP - VERSIONS 55 + 56 (19 November 2026)
Uploaded to GitHub directly by Claude (Agent R). This zip is for your reference only - no need to upload it.

FILES IN THIS VERSION
index.html, sw.js (cache meezab-v57), live-kaaba.webp (new), README.txt.

WHAT IS NEW IN VERSION 55 - LIVE FROM MAKKAH
- New tile on Home just below the Hajj 2027 packages: official Saudi Qur'an TV live stream from Masjid al-Haram.
- Your Kaaba photo as the tile picture, big glowing LIVE badge, Makkah time, gold play button.
- Plays with sound on tap (falls back to muted if the phone blocks sound). Own controls: Pause, Sound, Full screen.
- Pause then Play always jumps back to the live moment. Video stops when leaving Home or locking the phone.
- Nothing loads until tapped, so Home stays as fast as before.

WHAT IS NEW IN VERSION 56 - URDU & GUJARATI READABILITY
- Urdu letters about 12% bigger and slightly bolder; more space between lines so words no longer overlap.
- Package titles no longer overlap the small line above them.
- Gujarati letters about 20% bigger and slightly bolder.

EARLIER - VERSION 54 - MY HAJJ PAGE REDESIGN (about half the length)
- QR badge moved to the top inside a boarding-pass style card (name, package, code, QR). Tap the QR to enlarge it.
- Flight countdown removed from My Hajj (still on the Home tile).
- "I am lost" is now a slim red bar with a pulsing pin; Call leader / Office / Take me to my hotel as 3 small buttons.
- Messages: newest 2 shown, "Show all" for the rest (opens by itself if an older one is unread).
- My trip (flights + hotels), My documents and Checklist now fold open/closed with smooth transitions.
- Tools row: Tawaf counter, Qibla, Recommend a relative. Duplicate group-leader card removed.
- Fixed "Group Group A" showing twice.

index.html, sw.js (cache meezab-v47), README.txt.

WHAT IS NEW IN VERSION 45
- Sa'i counter now shows a straight path between SAFA and MARWAH (instead of the ring): a gold dot stands where
  the pilgrim is and walks to the other hill after each counted round; arrows show the next direction; green-light
  section ("men walk faster"); 7 small circles fill as rounds finish; round 7 ends at Marwah. Urdu: Safa on the right.
  Same protection: only a 1-second press-and-hold counts. Tawaf keeps its anti-clockwise ring.

EARLIER - VERSION 44
- Shorter Home (about 18% less scrolling): removed the duplicate family section (still on Contact), the
  Register / News / Contact shortcut tiles and the long FAQ cards. Umrah and "Questions pilgrims ask" are
  now two slim rows (Questions opens the full FAQ on Packages). Install buttons unchanged.
- Swipe left/right on a tab page to move between tabs (reversed in Urdu).
- New Tawaf & Sa'i counter page (tile on Home): a round counts only with a 1-second press-and-hold; taps,
  short presses, sliding fingers and a second hold within 2.5 s are ignored. Undo / Start again also need a
  hold. Count saved on the phone, screen stays on, ring fills anti-clockwise. Sa'i shows the next direction
  (Safa -> Marwah); Tawaf shows the start corner and the Rabbana atina dua with its meaning.

EARLIER - VERSION 43
- News page: news from the Google Sheet now shows in the reader's language (Urdu / Hindi / Gujarati / English)
  with "date - source" and a "Source" link, newest on top. Ready for the fully automatic daily news
  (Sheet script v5 - see SHEET-UPDATE-STEPS-v5.txt in the Project). Works with the old Sheet script too.

EARLIER - VERSION 41-42
- v42 Home: "Share your Hajj 2027 card" and "Invite your family" removed. New tile next to Qibla:
  1 SAR = Rs xx.xx (Saudi Riyal to Rupee market rate, updated daily, for reference; banks/exchangers may differ;
  credit "Rates By Exchange Rate API" as its free terms require). New slim "Share this app" card: Share button
  opens the phone's share menu (WhatsApp, SMS, any app); small Install button beside it until installed.
- v41 Speed: first open downloads only the essentials; other offline files are saved quietly 30 s later
  (not on Data Saver / slow internet). 11 older photos 40% lighter, same look. Data Saver / 2G / 3G: still picture
  instead of the opening video (all 16 Home photos kept). Gold sparkles start after the opening screen;
  fewer on older phones. All other animations and effects unchanged.

EARLIER - VERSION 40
- Fix: phones kept showing the old version (still picture, Home photos not changing). The app now always checks
  GitHub for the newest version, fills its offline copy straight from GitHub, and reloads itself once if a newer
  version arrives within 15 seconds of opening.
- Phones with "Remove animations" switched on now also get the Meezab video and the soft Home photo fade.

EARLIER - VERSION 38-39
- v39 Opening screen: silent looping video of the Meezab-e-Rahmat (golden spout of the Kaaba in rain) behind
  the logo, every time the app opens. Improved: corners removed, deeper black, richer gold, cleaner picture,
  seamless loop, 7.8 MB -> 0.7 MB. Brighter than the old photo, not too bright. Talbiyah sound unchanged.
  Offline / iPhone Low Power Mode: a still frame shows instead.
- v38 Home top banner slideshow: all 16 photos (11 old + 5 new) in random order, about 4 seconds each,
  1.5-second soft fade, slow zoom. New photos shrunk to 86-178 KB each. Pauses when Home is not on screen.

EARLIER - VERSION 37
- One-tap install. Chrome allows its install pop-up only after a visitor has been on the page a short while.
  Opening screen: if Chrome is ready, Install opens the pop-up at once; if not, the visitor enters the app
  and sees "Install will be ready in a few seconds".
- New floating gold "Install" button on every page: dim with a turning ring while Chrome is not ready,
  glows when ready, one tap = install pop-up. x hides it until the app is opened again; gone once installed.
  Sits above the "Register interest" bar on package pages; hidden on the enquiry form.
- iPhone and Instagram/Facebook still show the step-by-step help (no install pop-up possible there).
- The offline part starts right after the page loads (was 2.5 s later).

EARLIER - VERSION 35-36
- v35 Urdu letters fixed: on Android phones, bold Urdu lost the top line of the letter kaf
  (Package read wrong, Makkah read wrong, "Dekhein" read wrong). New fixed-weight Urdu fonts draw the letter in one piece.
- v35 Bottom tab "Feedback" is now "Videos & Feedback" (Urdu, Hindi, Gujarati too); the page heading matches.
- v35 Two-line tab names in Urdu no longer overlap.
- v36 Opening screen: big gold "Install the app" button and an outlined "Tap to enter" button.
  Android: opens the install pop-up, then enters the app. iPhone: shows the Add to Home Screen steps.
  Instagram/Facebook: shows "Open in browser" help. Already installed: only "Tap to enter" shows.
  While the Install button shows, the opening screen waits for a tap (no automatic close).
  The Home "Install the app" card stays as a second chance.

EARLIER - VERSION 33-34
- v34 License & Achievements: the 3 portrait certificates now sit together in one row, then the 4 landscape ones full width;
  each tile has a small flag badge; heading "Certificates & awards".
- v33 Talbiyah (labbaik Allahumma labbaik) on the splash screen and the Home banner: the small marks above the letters
  are no longer cut at the top on phones. Same font, colour and animation.

EARLIER - VERSION 31-32
- v32 New tab "License & Achievements" (before Contact): Verified seal, Haj 2027 quota 74 pilgrims, HGO ID MH01759627,
  Category I, Registration No., IATA code 14330982, Munazim No. 1089, Federation membership 20190019;
  "Verify it yourself" buttons (official Ministry list PDF page 21 S.No. 627, IATA code check);
  7 certificates and mementos (Govt of India, Saudi Arabia, IATA, Federation) - tap to open full screen, swipe, zoom.
  The 3 gold badges on Home also open this page.
- v31 Home: the Hajj 2027 packages now come right after the Arafah countdown (prayer times, Share, Qibla and Invite below).

EARLIER - VERSION 30
- v30 WhatsApp / Facebook link preview: gold "Meezab E Rahemat - Hajj 2027 Packages" card with the Kaaba photo.
- v30 Faster first open on slow mobile data: home photo ready in about 3.6 s instead of 8.5 s (slow 4G test);
  pictures lower on the page wait until the home photo is in; the offline copy downloads after the app has opened.
- v30 Works the same in Chrome, Safari (iPhone), Samsung Internet, Firefox and Edge; "Install the app" help fits each browser
  and tells people inside Instagram / Facebook to tap "Open in browser" first.
- v29 Long Stay + Signature, "Makkah shifting accommodation": new animation - Hilton Convention next to the Haram,
  "Before Hajj", pilgrims and luggage on the bus to the shifting hotel in Aziziya, farther from the Haram.
- v28 Excludes animation: fixed the glitch where the previous picture flashed back for a moment when the next item came.

EARLIER IN VERSION 25-27
- v25 Feedback > "Videos from our journeys": every Instagram video card now shows a real picture from the video (21 thumbnails: Hotel 6, Food 4, Ziyarat 3, Hajj 5 days 3, Orientation 3, Hujjaj reviews 4-5).
- v26 Package Excludes animation: the original animation is back (red line + red X on each item, NOT INCLUDED stamp at the end), slower for longer text (3-7 seconds per item), the changing note is now inside the picture box, pause and arrow buttons and the full list at the end kept.
- v27 Home: "Invite your family" card – the pilgrim types their name once and shares a personal link on WhatsApp; enquiries through it show "via invite: <name>" in the Google Sheet. "Install the app" button (Android install prompt, iPhone help). Package links: add ?p=long, ?p=signature or ?p=short to the app link to open that package directly.

WHAT IS NEW SINCE VERSION 11 (the live version)
- v12 Home: "Questions pilgrims ask" – all 8 FAQs as sideways-swipe cards (replaces the Ziyarat photo banner).
- v13 Signature package: animated itinerary with "Play the journey"; length 38-40 days; "Dates are approximate (± 2 days)".
- v14 Short package: animated itinerary with "Play the journey" (Makkah shifting hotel > Hajj > shifting hotel > Madinah, Swiss International).
- v15 Contact: Facebook button next to Instagram ("Open map" now full width).
- v16 Home: countdown to the Day of Arafah 2027; prayer times for Makkah, Madinah and the pilgrim's own city (choose a city or use location);
  "Share your Hajj 2027 card" (name + city card to share on WhatsApp/Instagram); Qibla compass.
- v17 Feedback: "Videos from our journeys" – Instagram reels in 6 tabs (Hujjaj reviews, Food, Hotel, Ziyarat, Hajj 5 days, Orientation & welcome), gold clip-art covers; tap opens the reel in Instagram.
- v18 Feedback: "Rate us on Google" card (opens Google Maps to write a review).
- v19 Long Stay offer: old price ₹8,00,000 big and clear with a red strike line, "Save ₹1,30,000" badge, strike + pop animation with sound.
- v20 Signature package: opening animation – black-and-gold envelope, gold wax seal with the Meezab logo, flap opens and the Signature card slides out.
- v21 Sounds (Agent A): richer natural sounds that vary each time – wooden clicks, swishes, paper flick, bells, jet pass-by, bus engine, water drops; itinerary stops: Madinah doves, Makkah crowd murmur, Hajj desert wind. No music.
- v22 Privacy policy page (privacy.html) + a link to it in the app (Home and Contact).
- v23 Excludes ("Not included") player: readable timing, controls (previous / pause-play / next, counter), full list at the end.
- v24 Google Sheet connected: registrations and feedback are saved in the Sheet; enquiry emails go to Basil and Sulait via the Sheet script.
  Spam protection (hidden trap field + form time check). New "Rate us on Google" link (opens the write-a-review box directly).
- Everything in English, Urdu, Hindi and Gujarati.

EARLIER VERSIONS (already live)
- v11 Long Stay animated itinerary, 41-44 days. v10 hotel photo galleries and slideshows. v8-v9 FAQ, Taif, Mashaer and orientation tiles, Hajj kit, louder sounds.

WHERE THINGS ARE INSIDE index.html
- Prices, offer price, photos and routes of each package: "const PKM="   Save amount: "SAVE_AMT="
- Package text in each language: "const PKT="
- Hotel photos: "const HILTON_MK=", "const CROWNE_MD=", "const SWISS_MD=", "const MANAZIL_MD=", per package "const HOTELS="
- Animated itineraries: "const LSI=" (Long Stay, with "sg:" Signature and "sh:" Short parts); which packages use it: "const LSI_ON="
- Home FAQ cards: "const HFQ="   Countdown/prayer times/share card/Qibla texts: "const MZ="   Indian city list: "const MZCITIES="
- Instagram reels per category: "IGV="   Rate us on Google link: "GLINK="
- Exclusions: "const EXC="   Hajj news: "const NEWS="   FAQ: "const FAQ="   Other app text: "const T="
- WhatsApp number: OFFICE_WA='917038422399'
- Google Sheet link for leads and feedback: LEAD_URL= (connected in v24)

SOUNDS
The Talbiyah plays when the visitor taps "Tap to enter". Visitors can mute everything with the speaker button at the top of the home screen.
