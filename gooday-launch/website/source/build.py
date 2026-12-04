#!/usr/bin/env python3
"""Builds the Gooday waitlist pages (fibre, night) into the folder given as argv[1]."""
import sys, os, json

OUT = sys.argv[1]
PRE = sys.argv[2] if len(sys.argv)>2 else '/assets/'

CSS = """
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'DM Sans',system-ui,-apple-system,'Segoe UI',sans-serif;-webkit-font-smoothing:antialiased}
img{max-width:100%;display:block}
a{color:inherit}
h1,h2,h3{font-family:Fredoka,'DM Sans',system-ui,sans-serif;font-weight:600;line-height:1.04;margin:0;letter-spacing:-.01em;color:var(--brand)}
p{margin:0}
:focus-visible{outline:3px solid var(--brand);outline-offset:3px;border-radius:8px}
.wrap{width:min(1080px,100% - 32px);margin-inline:auto}
header{padding:16px 0 4px}
.logo{display:inline-flex;flex-direction:column;align-items:center;text-decoration:none;color:var(--brand)}
.logo b{font-family:Fredoka,sans-serif;font-weight:600;font-size:30px;letter-spacing:-.02em;line-height:1}
.logo svg{width:30px;height:10px;margin-top:-2px}
.hero{display:grid;grid-template-columns:1.05fr .95fr;gap:44px;align-items:center;padding:20px 0 48px}
h1{font-size:clamp(40px,6.4vw,66px);position:relative}
h1 .u{position:relative;white-space:nowrap}
h1 .u::after{content:"";position:absolute;left:2%;right:4%;bottom:-.14em;height:.16em;background:var(--lime);border-radius:99px;transform:rotate(-1.2deg)}
.spark{display:inline-block;width:.62em;height:.62em;vertical-align:top;margin-left:.08em;color:var(--lime)}
.lede{font-size:19px;color:var(--muted);margin:22px 0 22px;max-width:30em}
.lede b{color:var(--ink)}
.card{background:var(--card);border-radius:24px;padding:20px;box-shadow:0 1px 0 rgba(0,0,0,.03),0 30px 60px -40px var(--shadow)}
.label{display:block;font-weight:700;font-size:14px;margin:0 0 10px}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 16px;border:0;padding:0}
.chips legend{padding:0}
.chip{position:relative}
.chip input{position:absolute;opacity:0;inset:0;margin:0;cursor:pointer}
.chip span{display:inline-flex;align-items:center;gap:8px;border:2px solid var(--line);background:#fff;border-radius:999px;padding:9px 15px;font-weight:700;font-size:15px}
.chip i{width:12px;height:12px;border-radius:50%}
.chip input:checked+span{border-color:var(--brand);background:var(--tint);box-shadow:0 0 0 1px var(--brand)}
.chip input:focus-visible+span{outline:3px solid var(--brand);outline-offset:2px}
.row{display:flex;gap:8px;flex-wrap:wrap}
input[type=email]{flex:1 1 220px;min-width:0;padding:16px 18px;border-radius:999px;border:2px solid var(--line);font:inherit;font-size:16px;background:#fff;color:var(--ink)}
input[type=email]:focus{outline:0;border-color:var(--brand)}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:10px;background:var(--brand);color:#fff;border:0;border-radius:999px;padding:16px 26px;font:600 18px Fredoka,'DM Sans',sans-serif;cursor:pointer;text-decoration:none;transition:transform .15s,filter .15s;box-shadow:0 10px 22px -12px var(--brand)}
.btn:hover{transform:translateY(-1px);filter:brightness(1.12)}
.btn svg{width:20px;height:20px}
form .btn{flex:1 1 auto}
.small{font-size:13px;color:var(--muted);margin-top:12px}
.thanks{display:none;text-align:center;padding:10px 4px}
.thanks h3{font-size:28px;margin-bottom:6px}
.thanks p{color:var(--muted)}
.art{position:relative;border-radius:28px;overflow:hidden;background:var(--tint);aspect-ratio:709/570;box-shadow:0 40px 70px -46px var(--shadow)}
.art img{width:100%;height:100%;object-fit:cover}
.art .tag{position:absolute;left:12px;bottom:12px;background:rgba(255,255,255,.88);backdrop-filter:blur(6px);border-radius:999px;padding:5px 12px;font-size:12px;color:var(--muted)}
.strip{background:var(--brand);color:#fff}
.strip ul{display:flex;flex-wrap:wrap;justify-content:center;gap:8px 40px;list-style:none;margin:0;padding:16px 0;font:600 19px Fredoka,sans-serif}
.strip li::before{content:"";display:inline-block;width:9px;height:9px;border-radius:50%;background:var(--lime);margin-right:10px;vertical-align:middle}
section{padding:64px 0}
section h2{font-size:clamp(30px,4vw,42px);margin-bottom:24px}
.facts{display:grid;grid-template-columns:repeat(4,1fr);gap:12px}
.fact{background:var(--card);border-radius:20px;padding:18px 12px;text-align:center}
.fact b{display:block;font:600 34px/1 Fredoka,sans-serif;color:var(--brand);margin-bottom:6px}
.fact span{font-size:14px;color:var(--muted)}
.note{font-size:13px;color:var(--muted);margin-top:14px}
.how{display:grid;grid-template-columns:repeat(3,1fr);gap:14px}
.how div{background:var(--card);border-radius:20px;padding:22px}
.how em{font-style:normal;display:inline-flex;width:36px;height:36px;border-radius:50%;background:var(--brand);color:#fff;align-items:center;justify-content:center;font:600 18px Fredoka,sans-serif;margin-bottom:12px}
.how h3{font-size:24px;margin-bottom:4px}
.how p{color:var(--muted)}
.tint{background:var(--tint)}
.faq{max-width:760px}
details{border-bottom:1.5px solid var(--line)}
summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;padding:18px 0;font:600 20px Fredoka,sans-serif;color:var(--brand)}
summary::-webkit-details-marker{display:none}
summary::after{content:"+";font-size:26px;line-height:1;color:var(--brand)}
details[open] summary::after{content:"\\2013"}
details p{padding:0 0 18px;color:var(--muted)}
.final{background:var(--brand);color:#fff;text-align:center;padding:64px 0}
.final h2{color:#fff;margin-bottom:22px}
.final .btn{background:#fff;color:var(--brand)}
footer{padding:28px 0 110px;font-size:13px;color:var(--muted)}
footer p+p{margin-top:8px}
.sticky{position:fixed;left:12px;right:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:20;display:none;transform:translateY(150%);transition:transform .25s}
.sticky.show{transform:none}
.sticky .btn{width:100%;box-shadow:0 14px 30px -10px rgba(0,0,0,.45)}
@media (max-width:820px){
  .hero{grid-template-columns:1fr;gap:22px;padding-top:8px}
  .art{order:-1;aspect-ratio:16/9}
  h1{font-size:clamp(36px,10vw,48px)}
  .lede{margin:16px 0}
  .facts{grid-template-columns:repeat(2,1fr)}
  .how{grid-template-columns:1fr}
  section{padding:48px 0}
  .sticky{display:block}
}
@media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}*{transition:none!important}}
"""

ARROW = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 12h15M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
SPARK = '<svg class="spark" viewBox="0 0 24 24" aria-hidden="true"><path d="M5 9 2 6M12 6V1M19 9l3-3" fill="none" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/></svg>'
SMILE = '<svg viewBox="0 0 34 12" aria-hidden="true"><path d="M3 3c3 7 25 7 28 0" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/></svg>'

PIXEL = """<!-- Meta Pixel Code -->
<script>
!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?
n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;
n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;
t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,
document,'script','https://connect.facebook.net/en_US/fbevents.js');
fbq('init', 'YOUR_PIXEL_ID');
fbq('track', 'PageView');
</script>
<noscript><img height="1" width="1" style="display:none" src="https://www.facebook.com/tr?id=YOUR_PIXEL_ID&ev=PageView&noscript=1"/></noscript>
<!-- End Meta Pixel Code -->"""

PAGES = {
  'fibre': dict(
    title='Gooday Fibre + Greens Jelly: join the waitlist',
    desc='A little treat. A daily habit. Green grape Fibre + Greens Jelly with 6 g fibre per pouch. Not on sale yet: join the waitlist.',
    vars='--bg:#FAFAF4;--ink:#16301C;--muted:#55665A;--brand:#1E5B2C;--lime:#9CC83F;--tint:#EEF5E2;--card:#FFFFFF;--line:#DCE6CF;--shadow:rgba(30,91,44,.55);',
    form='waitlist-fibre',
    headlines={
      'treat':'A little treat.<br>A daily <span class="u">habit.</span>',
      'mixing':'No mixing.<br>No shaker.<br>Just <span class="u">squeeze.</span>',
      'go':'Goodness <span class="u">to go.</span>',
    },
    default='treat',
    lede='<b>Fibre + Greens Jelly</b> in one squeeze pouch. <b>6 g fibre</b> per pouch, about 25 kcal. Tear, squeeze, go.',
    vote=[('grape','Green grape','#8DC63F'),('peach','Peach','#F07A55'),('apple','Green apple','#5FA23A')],
    vote_label='Which flavour should we make first?',
    images={'grape':('@A@fibre-grape.webp','Gooday green grape Fibre + Greens Jelly pouch next to a shaker'),
            'peach':('@A@fibre-peach.webp','Gooday peach Fibre + Greens Jelly pouch in an open handbag'),
            'apple':('@A@fibre-grape.webp','Gooday Fibre + Greens Jelly pouch next to a shaker')},
    strip=['No powders','No shaker','No pills','Fits in your bag'],
    facts_title="What's in each pouch (planned)",
    facts=[('6 g','fibre'),('~25','kcal'),('&lt;2 g','sugar'),('1','pouch a day')],
    facts_note='Planned recipe for our first batch. Final numbers will be printed on the pack after lab testing.',
    how=[('Tear','Rip the top off. No scoop, no shaker, no water.'),('Squeeze','Eat the jelly straight from the pouch.'),('Go','Desk, car, gym bag. One a day, done.')],
    faq=[
      ('When can I buy it?',"Gooday is in development. We're finalising the recipe with our manufacturer. Waitlist members hear first, with first-batch pricing."),
      ('What does it taste like?','A soft fruit jelly you squeeze straight from the pouch. Green grape is first in line, and your vote helps us pick what comes next.'),
      ('What is it, exactly?',"A fruit jelly with 6 g of fibre and a little greens powder in each pouch. The full ingredient list and nutrition panel will be on the pack. Squeeze slowly. Not suitable for children under 5."),
      ('What happens to my email?','We use it only to tell you about Gooday. You can unsubscribe any time, and we never sell it. See our <a href="/privacy/">privacy policy</a>.'),
    ],
    final='Be first to try <span class="u">Gooday.</span>',
  ),
  'night': dict(
    title='Gooday Night Jelly: join the waitlist',
    desc='Good habits taste better. A grape evening jelly in a squeeze pouch. Not on sale yet: join the waitlist.',
    vars='--bg:#F8F5FD;--ink:#22143D;--muted:#625679;--brand:#3E2470;--lime:#B79CF2;--tint:#EEE7FA;--card:#FFFFFF;--line:#E0D6F2;--shadow:rgba(62,36,112,.6);',
    form='waitlist-night',
    headlines={
      'habits':'Good habits<br>taste <span class="u">better.</span>',
      'winddown':'Wind down<br>with <span class="u">Gooday.</span>',
    },
    default='habits',
    lede='<b>Grape evening jelly</b> in one squeeze pouch, planned with magnesium. A tasty little end to your day. Tear it, eat it, lights out.',
    vote=None,
    images={'grape':('@A@night-grape.webp','Gooday grape evening jelly pouch on a bedside table next to a lamp and sleep mask')},
    strip=['No powders','No pills','No glass of water','Fits on your bedside table'],
    facts_title="What's in each pouch (planned)",
    facts=[('Grape','flavour'),('Mg','magnesium, amount TBC'),('0','water needed'),('1','pouch in the evening')],
    facts_note='Planned recipe. Final ingredients and nutrition panel will be printed on the pack after lab testing.',
    how=[('Tear','Rip the top off. No glass of water to find.'),('Eat','Squeeze the jelly straight from the pouch, on the couch or in bed.'),('Lights out','Same time tomorrow. A small ritual that is easy to keep.')],
    faq=[
      ('When can I buy it?',"Gooday Night is in development. Waitlist members hear first, with first-batch pricing."),
      ('What does it taste like?','Grape. A soft jelly you eat straight from the pouch.'),
      ('Is it a medicine?',"No. It's a food in development, not a medicine. If you have trouble sleeping, a health condition or take medication, talk to your doctor or pharmacist."),
      ('What happens to my email?','We use it only to tell you about Gooday. You can unsubscribe any time, and we never sell it. See our <a href="/privacy/">privacy policy</a>.'),
    ],
    final='Join the Gooday Night <span class="u">waitlist.</span>',
  ),
}

FOOT = 'Not on sale yet. Concept pack shown. Nutrition figures are targets and will be confirmed before launch.'

def page(key, c):
    c=json.loads(json.dumps(c).replace('@A@',PRE))
    vote = ''
    if c['vote']:
        chips = ''.join(f'<label class="chip"><input type="radio" name="flavour" value="{v}"{" checked" if i==0 else ""}><span><i style="background:{col}"></i>{lab}</span></label>' for i,(v,lab,col) in enumerate(c['vote']))
        vote = f'<fieldset class="chips"><legend class="label">{c["vote_label"]}</legend>{chips}</fieldset>'
    else:
        vote = '<input type="hidden" name="flavour" value="grape-night">'
    img0 = list(c['images'].values())[0]
    facts = ''.join(f'<div class="fact"><b>{a}</b><span>{b}</span></div>' for a,b in c['facts'])
    how = ''.join(f'<div><em>{i+1}</em><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(c['how']))
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in c['faq'])
    strip = ''.join(f'<li>{s}</li>' for s in c['strip'])
    cfg = json.dumps({'headlines':c['headlines'],'default':c['default'],'images':c['images'],'page':key})
    return f"""<!doctype html>
<html lang="en-AU">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<meta property="og:title" content="{c['title']}">
<meta property="og:description" content="{c['desc']}">
<meta property="og:type" content="website">
<!--
  SETUP: see SETUP.md next to the gooday-site folder.
  Replace YOUR_PIXEL_ID with the Meta pixel ID (two places on this page).
  Ad links: /{key}/?ad=<headline key>&utm_source=meta&utm_campaign=waitlist_test&utm_content={{{{ad.name}}}}
  Headline keys: {', '.join(c['headlines'])}{'. Add &flavour=peach for the peach ad.' if c['vote'] else ''}
-->
{PIXEL}
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Fredoka:wght@600&display=swap" rel="stylesheet">
<link rel="preload" as="image" href="{img0[0]}">
<style>:root{{{c['vars']}}}{CSS}</style>
</head>
<body>
<header><div class="wrap"><a class="logo" href="#top" aria-label="Gooday"><b>gooday</b>{SMILE}</a></div></header>
<main id="top">
<div class="wrap hero">
  <div>
    <h1 id="headline">{c['headlines'][c['default']]}{SPARK}</h1>
    <p class="lede">{c['lede']}</p>
    <div class="card" id="join">
      <form id="waitlist" name="{c['form']}" method="POST" data-netlify="true" netlify-honeypot="company">
        <input type="hidden" name="form-name" value="{c['form']}">
        <p style="display:none"><label>Company <input name="company"></label></p>
        {vote}
        <input type="hidden" name="ad" id="f-ad">
        <input type="hidden" name="utm_source" id="f-src">
        <input type="hidden" name="utm_campaign" id="f-camp">
        <input type="hidden" name="utm_content" id="f-content">
        <label class="label" for="email">Get first-batch pricing</label>
        <div class="row">
          <input type="email" id="email" name="email" required placeholder="Your email" autocomplete="email">
          <button class="btn" type="submit">Join the waitlist {ARROW}</button>
        </div>
        <p class="small">Free to join. Not on sale yet, and you're not committing to buy. We'll email you before launch. No spam.</p>
      </form>
      <div class="thanks" id="thanks" role="status"><h3>You're on the list.</h3><p>We'll email you once before launch with first-batch pricing. Unsubscribe any time.</p></div>
    </div>
  </div>
  <div class="art"><img id="hero-img" src="{img0[0]}" alt="{img0[1]}" width="709" height="570"><span class="tag">Concept pack shown</span></div>
</div>

<div class="strip"><div class="wrap"><ul>{strip}</ul></div></div>

<section><div class="wrap">
  <h2>{c['facts_title']}</h2>
  <div class="facts">{facts}</div>
  <p class="note">{c['facts_note']}</p>
</div></section>

<section class="tint"><div class="wrap">
  <h2>How it works</h2>
  <div class="how">{how}</div>
</div></section>

<section><div class="wrap faq">
  <h2>Questions</h2>
  {faq}
</div></section>

<div class="final"><div class="wrap">
  <h2>{c['final']}</h2>
  <a class="btn" href="#join">Join the waitlist {ARROW}</a>
</div></div>
</main>

<footer><div class="wrap">
  <p>{FOOT}</p>
  <p>&copy; 2026 Gooday. A food product in development. <a href="/privacy/">Privacy</a></p>
</div></footer>

<div class="sticky" id="sticky"><a class="btn" href="#join">Join the waitlist {ARROW}</a></div>

<script>
(function(){{
var C={cfg};
var q=new URLSearchParams(location.search);
var ad=q.get('ad'); if(!C.headlines[ad]) ad=C.default;
var spark=document.querySelector('#headline .spark');
document.getElementById('headline').innerHTML=C.headlines[ad]; document.getElementById('headline').appendChild(spark);
document.getElementById('f-ad').value=ad;
document.getElementById('f-src').value=q.get('utm_source')||'';
document.getElementById('f-camp').value=q.get('utm_campaign')||'';
document.getElementById('f-content').value=q.get('utm_content')||'';
var img=document.getElementById('hero-img');
function setImg(f){{var i=C.images[f]; if(i){{img.src=i[0]; img.alt=i[1];}}}}
var fl=q.get('flavour');
var radios=document.querySelectorAll('input[name=flavour][type=radio]');
radios.forEach(function(r){{ if(r.value===fl) r.checked=true; r.addEventListener('change',function(){{setImg(r.value);}}); }});
if(fl) setImg(fl);

var form=document.getElementById('waitlist');
form.addEventListener('submit',function(e){{
  e.preventDefault();
  var fd=new FormData(form);
  var done=function(){{
    try{{fbq('track','Lead',{{content_name:C.page+':'+(fd.get('flavour')||''),content_category:ad}});}}catch(err){{}}
    form.style.display='none'; document.getElementById('thanks').style.display='block';
  }};
  var live=/^https?:/.test(location.protocol) && !/claude|localhost|127\\.0\\.0\\.1/.test(location.hostname);
  if(!live){{done();return;}} // preview: nothing is saved
  fetch('/',{{method:'POST',headers:{{'Content-Type':'application/x-www-form-urlencoded'}},body:new URLSearchParams(fd).toString()}})
    .then(function(r){{ if(r.ok) done(); else throw 0; }})
    .catch(function(){{ var s=form.querySelector('.small'); s.textContent="Sorry, that didn't go through. Please try again."; }});
}});

var sticky=document.getElementById('sticky'), join=document.getElementById('join'), fin=document.querySelector('.final');
if('IntersectionObserver' in window){{
  var vis={{}};
  var io=new IntersectionObserver(function(en){{en.forEach(function(x){{vis[x.target.id||'final']=x.isIntersecting;}});
    sticky.classList.toggle('show', !vis.join && !vis.final && join.getBoundingClientRect().top<0);}});
  io.observe(join); io.observe(fin);
}}
}})();
</script>
</body>
</html>
"""

for k, c in PAGES.items():
    os.makedirs(os.path.join(OUT, k), exist_ok=True)
    open(os.path.join(OUT, k, 'index.html'), 'w').write(page(k, c))
print('ok')
