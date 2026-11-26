# build_v67.py - Agent R full QA round (27 Nov 2026). Apply on the live v66 index.html + sw.js.
# Needs logo-centre.webp + logo-ring.webp (560x560, alpha) next to index.html; removes logo-spin.mp4.
#  1. Rotating logo: video -> 2 images (fixed centre + ring turned by the graphics chip, anticlockwise 12 s).
#     Fixes the opening screen dropping to ~30 fps (3 videos decoding at once). 420 KB -> 78 KB.
#  2. Splash logo glow: box-shadow pulse -> opacity pulse on a glow layer (no repaint every frame).
#  3. Lite mode for weak phones (<=2 GB RAM, Data Saver, or measured < ~45 fps on Home after opening):
#     stops only repaint-heavy decorations (gold text shine, glow pulses, drifting header pattern, light sweeps)
#     and switches pages with a fade instead of slide. Good phones keep every effect.
#  4. Old-phone safety: removed the 2 uses of "??" (ES2020) so the app script parses on iOS 12.2+ / Chrome 73+.
#  5. Floating Install button: fades away while scrolling, comes back when scrolling stops; pages get extra
#     bottom space while it is shown so it never permanently covers the last button (e.g. Facebook on Contact).
import sys, re, os
p = sys.argv[1] if len(sys.argv) > 1 else '.'
f = p + '/index.html'
s = open(f, encoding='utf8').read()

def rep(old, new, count=1):
    global s
    n = s.count(old)
    assert n == count, (old[:70], n)
    s = s.replace(old, new)

# 1) logo markup
rep('<video class="slogo mzspin" poster="logo.webp" muted loop playsinline preload="auto" disablepictureinpicture '
    'width="512" height="512" role="img" aria-label="Meezab E Rahemat"></video>',
    '<span class="slogo mzl" role="img" aria-label="Meezab E Rahemat"><img src="logo-centre.webp" alt="" width="560" height="560" '
    'fetchpriority="high" decoding="async"><img class="mzr" src="logo-ring.webp" alt="" width="560" height="560" decoding="async"></span>')
rep('<video class="lg mzspin" poster="logo.webp" muted loop playsinline preload="metadata" disablepictureinpicture '
    'width="50" height="50" aria-hidden="true" tabindex="-1"></video>',
    '<span class="lg mzl" aria-hidden="true"><img src="logo-centre.webp" alt="" width="50" height="50" decoding="async">'
    '<img class="mzr" src="logo-ring.webp" alt="" width="50" height="50" decoding="async"></span>', 2)

# remove v66 logo CSS + JS
rep('''
/* v66: rotating logo video (big on the opening screen) */
video.mzspin{display:block;object-fit:cover;background:#08070A url(logo.webp) center/cover;border-radius:50%;overflow:hidden;pointer-events:none}
#spl .slogo{width:min(66vw,38vh,300px);height:auto;aspect-ratio:1/1;box-shadow:0 0 0 3px #08070A,0 0 0 5px #D9B44A,0 0 80px #E6C36A77}
.spx .slogo{width:min(60vw,32vh,270px)}
''', '')
i = s.index('\n/* v66: rotating logo – plays while visible')
j = s.index('/* v36: Install + Enter buttons on the opening screen', i)
s = s[:i + 1] + s[j:]

# 3) CSS
css = '''
/* v67: rotating logo = fixed centre + turning ring (GPU only, no video) */
.mzl{display:block;position:relative;border-radius:50%;background:#08070A}
.mzl>img{position:absolute;inset:0;width:100%;height:100%;border-radius:50%;pointer-events:none;-webkit-user-select:none;user-select:none}
.mzl>.mzr{animation:mzr 12s linear infinite;will-change:transform}
@keyframes mzr{to{transform:rotate(-360deg)}}
#spl .slogo{width:min(66vw,38vh,300px);height:min(66vw,38vh,300px);box-shadow:0 0 0 3px #08070A,0 0 0 5px #D9B44A,0 0 60px #E6C36A66;animation:in1 1.1s cubic-bezier(.2,.8,.2,1) both}
#spl.spx .slogo{width:min(60vw,32vh,270px);height:min(60vw,32vh,270px)}
#spl .slogo::after{content:"";position:absolute;inset:0;border-radius:50%;box-shadow:0 0 0 5px #F8E4A6,0 0 90px 6px #E6C36Aaa;opacity:0;animation:mzglow 3s 1.1s ease-in-out infinite;pointer-events:none}
@keyframes mzglow{50%{opacity:1}}
@media (prefers-reduced-motion:reduce){.mzl>.mzr,#spl .slogo::after{animation:none}}
/* v67: lite mode (weak phones) - only repaint-heavy decorations stop; layout and content unchanged */
.lite .shine,.lite .glowb,.lite .pl,.lite .sub::before,.lite .sc .seal,.lite .sc .brand,.lite #fib .fb1,.lite .offer,
.lite .zcd1 .cd span,.lite .zcd2 .cd span,.lite #spl .slogo::after,.lite .lvlive,.lite .lvpl,.lite .lvv .lvbp{animation-name:none!important}
.lite .mzsw{display:none!important}
.lite .scr,.lite .scr.on,.lite .scr.out{transform:none!important}
/* v67: Install button steps aside while scrolling; pages keep room for it */
#fib.fzs{opacity:0;transform:translateY(14px);pointer-events:none}
.hasfib .scr{padding-bottom:86px}
'''
rep('</style>\n</head>', css + '</style>\n</head>')

# 4) "??" -> ES2019
rep("const mz=k=>(MZ[lang]||MZ.en)[k]??MZ.en[k];",
    "const mz=k=>{const v=(MZ[lang]||MZ.en)[k];return v!=null?v:MZ.en[k]};")
rep("i=tabm[cur]??-1,", "i=(tabm[cur]!=null?tabm[cur]:-1),")

# 3b + 5) JS: lite detection + Install-button scroll behaviour
js = '''
/* v67: lite mode for weak phones + adaptive check (measured on Home after the opening screen) */
(function(){const H=document.documentElement,lite=()=>H.classList.add('lite');
 try{const dm=navigator.deviceMemory||8,k=navigator.connection;
  if(dm<=2||(k&&k.saveData))lite()}catch(e){}
 if(RM||H.classList.contains('lite'))return;
 function probe(){if(document.hidden||cur!=='home'){setTimeout(probe,3000);return}
  const t=[];let l=0;function f(n){if(l)t.push(n-l);l=n;if(t.length<120)requestAnimationFrame(f);else if(t.filter(x=>x>20).length>12)lite()}requestAnimationFrame(f)}
 const sp=$('#spl');if(sp&&!sp.classList.contains('x'))new MutationObserver((m,o)=>{if(sp.classList.contains('x')){o.disconnect();setTimeout(probe,1800)}}).observe(sp,{attributes:true,attributeFilter:['class']});else setTimeout(probe,1800)})();
/* v67: Install button fades out while the page scrolls, back 1.2 s after scrolling stops */
(function(){let t=0;document.addEventListener('scroll',e=>{const f=document.getElementById('fib');if(!f||f.hidden||!e.target.closest||!e.target.closest('.scr'))return;
 f.classList.add('fzs');clearTimeout(t);t=setTimeout(()=>f.classList.remove('fzs'),1200)},{passive:true,capture:true});
 const sync=()=>{const f=document.getElementById('fib');app.classList.toggle('hasfib',!!(f&&!f.hidden))};
 setTimeout(()=>{const f=document.getElementById('fib');if(!f)return;sync();new MutationObserver(sync).observe(f,{attributes:true,attributeFilter:['hidden']})},0)})();
'''
anchor = "/* v36: Install + Enter buttons on the opening screen"
rep(anchor, js + anchor)

open(f, 'w', encoding='utf8').write(s)

# sw.js: new cache name, pre-cache the logo images
w = open(p + '/sw.js', encoding='utf8').read()
w2 = re.sub(r"meezab-v\d+", "meezab-v68", w, count=1)
w2 = w2.replace("'logo.webp',", "'logo.webp','logo-centre.webp','logo-ring.webp',", 1)
assert w2 != w and 'logo-ring.webp' in w2
open(p + '/sw.js', 'w', encoding='utf8').write(w2)
if os.path.exists(p + '/logo-spin.mp4'):
    os.remove(p + '/logo-spin.mp4')
print('v67 applied')
