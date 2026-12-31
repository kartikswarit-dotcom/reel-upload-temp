import re,sys
css=open('style.css').read()
VID='https://videos.flexifunnels.io/18643/videos/vsl-workshop_2aetojum.mp4'
IMG=sys.argv[1]; TY=sys.argv[2]; P=sys.argv[3]; FORM=open(sys.argv[4]).read() if len(sys.argv)>4 else '<!--FLEXI_LEAD_FORM: first_name, email, phone, city, currently, joined_any_courses/mentorships, end_of_the_masterclass-->'
WA='https://chat.whatsapp.com/JPeX0zzngeEEF6xUmFqgQl'
def head(t,d,extra=''):
    return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title><meta name="description" content="{d}"><meta name="theme-color" content="#6366f1">{extra}
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;600;700;800&family=Sora:wght@700;800&display=swap" rel="stylesheet">
<style>{css}</style></head>'''
nav='<div class="nav"><i></i><span class="logo">ecom<b>wins</b></span><i></i></div>'
foot=f'''<footer><span class="logo">ecom<b>wins</b></span>
<p>Email us: <a href="mailto:helpecomwins@gmail.com">helpecomwins@gmail.com</a></p>
<p><a href="{P}privacy">Privacy Policy</a> &nbsp;|&nbsp; <a href="{P}terms">Terms &amp; Conditions</a></p>
<p>Earnings disclaimer: any sales figures on this page or in the video are shown for illustration. They are sales, not profit, and not a promise of what you will earn. Selling online takes work, time, skill and money for ads, and many people who start do not make a profit. This workshop is educational and is not financial advice. We may offer a paid program during or after it, and you are free to say no.</p>
<p>This site is not part of the Facebook website or Meta Platforms, Inc., and is not endorsed by Meta in any way. All logos and trademarks belong to their owners. None of these companies endorses this workshop.</p>
<p>© 2026 EcomWins, a division of Hubbazzar. All rights reserved.</p></footer>'''
def ic(p): return f'<svg viewBox="0 0 24 24" aria-hidden="true">{p}</svg>'
who=[('<rect x="3" y="7" width="18" height="13" rx="2"/><path d="M8 7V4h8v3M3 13h18"/>','You Have A 9-To-5 Job','You want to build something of your own in the evenings, without leaving the salary you depend on.'),
('<circle cx="12" cy="8" r="4"/><path d="M4 21c0-4 3.500-7 8-7s8 3 8 7"/>','You Work Alone','You have no team and no office, and you want AI tools to take on the work you would otherwise pay people for.'),
('<path d="M6 4h12M6 9h12M9 4c6 0 6 9 0 9H6l8 7"/>','You Have A Small Budget','You are ready to put in a small amount for ads and tools, and you want to test a product before spending more.'),
('<path d="M3 4h3l2 12h11l2-8H7"/><circle cx="9" cy="20" r="1.500"/><circle cx="18" cy="20" r="1.500"/>','You Tried Dropshipping Before','Your last store did not work, and you want to see which step went wrong and how to fix it.'),
('<path d="M12 3v18M3 12h18"/><circle cx="12" cy="12" r="9"/>','You Already Run A Business','You want to add an online store beside it, without filling a godown with stock.')]
learn=[('Product Research','How to find a product people are already buying, and check the supplier and your margin before you spend a rupee on ads.'),
('Your Store With AI','Watch a store come together live with AI, including product titles, descriptions and creatives.'),
('Meta Ads Structure','The simple ads structure to start with, explained on screen, and the beginner mistakes that burn a budget.'),
('Your First Order','What happens after an order comes in: supplier, dispatch, delivery, and how to keep returned COD parcels under control.')]
faq=[('Is the workshop really free?','Yes. You pay nothing to register or attend. We may offer a paid program at the end, and it is your choice whether to join it.'),
('Is it live or a recording?','It is live on Zoom, so you can ask questions. The recording is not shared, so please attend on time.'),
('Do I need any experience?','No. We start from the basics and go step by step. If you can use WhatsApp and a browser, you can follow along.'),
('How much money do I need to start?','The workshop is free. Starting a store needs a small budget of your own for ads, tools and the website. We go through this openly in the session.'),
('How do I get the joining link?','After you register, you will see a button to join our WhatsApp community. The Zoom link is shared there.'),
('Can I join from my phone?','Yes. A laptop makes it easier to follow the screen share, but a phone works.')]
cta='<a class="btn" href="#register">Join The Free Workshop</a>'
mq='<div class="ls">'+''.join(f'<img src="{IMG}logos/{k}.png" alt="{a}" height="34">' for k,a in [('shopify','Shopify'),('meta','Meta'),('facebook','Facebook'),('instagram','Instagram'),('whatsapp','WhatsApp'),('zoom','Zoom')])+'</div>'
land=head("Free Live Workshop: AI + Dropshipping For 9-5 Professionals | EcomWins","A free live workshop in Hindi on starting an online store with AI: product research, store, Meta ads and your first order.",f'<meta property="og:title" content="Free Live Workshop: Start Your Online Store With AI"><meta property="og:image" content="{IMG}poster.jpg">')+f'''
<body>{nav}
<div class="hero" id="hero">
<span class="note">Free live class on Friday, 1 January 2027. Register before it starts</span><br>
<span class="tag">Free live workshop · 1 January 2027</span>
<p class="pre">Replace <b>Guesswork</b> &amp; <b>Manual Work</b> With A Simple 3-Step AI Store System</p>
<h1>The Free Live Workshop That Combines <em>AI, Dropshipping &amp; Real Store Numbers</em> To Help 9-5 Professionals Start Online In 2027</h1>
<p class="sub">See how AI helps with your product research, store design and ad creatives, so you don't have to <b>figure it out alone</b> or <b>hire a team</b></p>
<div class="vid"><video id="v" src="{VID}" poster="{IMG}poster.jpg" muted autoplay playsinline preload="metadata"></video><button class="snd" id="snd" type="button"><span>{ic('<path d="M4 9v6h4l5 4V5L8 9z"/><path d="M17 9l4 6M21 9l-4 6"/>')}Tap to play with sound</span></button></div>
<div class="det"><div><small>DATE</small><b>Fri, 1 Jan</b></div><div><small>DURATION</small><b>2 Hours</b></div><div><small>LANGUAGE</small><b>Hindi</b></div><div><small>PLATFORM</small><b>Zoom</b></div></div>
{cta}
<div class="tm" hidden><div class="tt" role="timer"><b>3</b><b>5</b><i>:</i><b>0</b><b>0</b></div><p>Complete your<br>free registration</p><s></s></div>
<!-- Countdown: set data-event to the real start time, e.g. 2027-01-03T19:00:00+05:30, and it appears by itself -->
<div class="cd" id="cd" data-event="" hidden><div><b>00</b><small>DAYS</small></div><div><b>00</b><small>HRS</small></div><div><b>00</b><small>MIN</small></div><div><b>00</b><small>SEC</small></div></div>
</div>
<div class="mq"><p>TOOLS AND PLATFORMS WE COVER</p><div class="mv">{mq}{mq}{mq}{mq}</div></div>
<section class="alt"><span class="tag rv">Who this is for</span><h2 class="rv">This Workshop Is <em>For You If...</em></h2>
<div class="list">{''.join(f'<div class="c rv">{ic(a)}<div><h3>{b}</h3><p>{c}</p></div></div>' for a,b,c in who)}</div>
<div class="no rv"><h3>Please Don't Join If...</h3><ul><li>You want a list of "winning products" to copy</li><li>You want quick money without doing the work</li><li>You are not ready to act on what you learn</li></ul></div>
{cta}</section>
<section><span class="tag rv">Curriculum</span><h2 class="rv">What You Will <em>Learn In This Workshop</em></h2>
<div class="list">{''.join(f'<div class="l l{i+1} rv"><h3>{a}</h3><p>{b}</p></div>' for i,(a,b) in enumerate(learn))}</div>{cta}</section>
<section class="alt"><span class="tag rv">Your mentor</span><h2 class="rv">Meet <em>Your Mentor</em></h2>
<div class="men rv"><img src="{IMG}host.jpg" alt="Reyansh Kumar" width="840" height="1120"><div><h3>Reyansh Kumar</h3><p class="r">Your Host At EcomWins | 6 Years Of Running Meta Ads</p>
<p>Reyansh runs his own Shopify stores for the Indian market and has spent six years running Meta ads for them.</p><p>In this workshop he opens up how he works: picking the product, building the store with AI, and running the ads.</p>
<ul><li>₹15 Cr+ in Shopify sales across his stores</li><li>₹50 Cr+ spent on Meta ads</li><li>6 years of running Meta ads</li></ul></div></div></section>
<section><span class="tag rv">FAQ</span><h2 class="rv">Before <em>You Decide</em></h2><div class="fq">{''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q,a in faq)}</div></section>
<section class="end" id="end"><h2>You're One Free Seat Away From Seeing <em>How This Actually Works.</em></h2><p>Live on Zoom, in Hindi, about 2 hours. See the product, the store and the ads come together, then ask your questions.</p><p class="urg">The class on Friday, 1 January 2027 is free and happens live. Register now so you don't miss it.</p><div class="tm" hidden><div class="tt" role="timer"><b>3</b><b>5</b><i>:</i><b>0</b><b>0</b></div><p>Complete your<br>free registration</p><s></s></div><div class="cd" id="cd2" hidden><div><b>00</b><small>DAYS</small></div><div><b>00</b><small>HRS</small></div><div><b>00</b><small>MIN</small></div><div><b>00</b><small>SEC</small></div></div>{cta}</section>
{foot}
<div class="bar" id="bar"><div><b>FREE</b><small>Live class · Fri, 1 Jan</small></div><a class="btn" href="#register">Claim My Free Seat</a></div>
<div class="modal" id="register" role="dialog" aria-modal="true" aria-labelledby="mt"><div class="mb"><button class="x" type="button" aria-label="Close">&times;</button><h2 id="mt">Register For The <em>Free Workshop</em></h2><p class="n">After submitting you will get a button to join the WhatsApp community. The workshop link is shared there.</p>
{FORM}
</div></div>
<script>
(function(){{var d=document,q=function(s){{return [].slice.call(d.querySelectorAll(s))}},io='IntersectionObserver' in window;
if(io){{d.documentElement.classList.add('js');var o=new IntersectionObserver(function(e){{e.forEach(function(x){{if(x.isIntersecting){{x.target.classList.add('in');o.unobserve(x.target)}}}})}},{{rootMargin:'0px 0px -6% 0px'}});q('.rv').forEach(function(e){{o.observe(e)}});
var a=true,b=false,bar=d.getElementById('bar'),u=function(){{bar.classList.toggle('on',!a&&!b)}};new IntersectionObserver(function(e){{a=e[0].isIntersecting;u()}}).observe(d.getElementById('hero'));new IntersectionObserver(function(e){{b=e[0].isIntersecting;u()}}).observe(d.getElementById('end'))}}
var v=d.getElementById('v'),s=d.getElementById('snd');s.addEventListener('click',function(){{v.muted=false;v.currentTime=0;v.controls=true;s.hidden=true;v.play()}});
var m=d.getElementById('register'),last;function close(){{m.classList.remove('on');d.body.classList.remove('lock');last&&last.focus({{preventScroll:true}})}}
q('a[href="#register"]').forEach(function(l){{l.addEventListener('click',function(e){{e.preventDefault();last=l;v.pause();m.classList.add('on');d.body.classList.add('lock');var i=m.querySelector('input:not([type=hidden])');i&&i.focus({{preventScroll:true}})}})}});
m.querySelector('.x').addEventListener('click',close);m.addEventListener('click',function(e){{if(e.target===m)close()}});d.addEventListener('keydown',function(e){{if(e.key==='Escape')close()}});
var c=d.getElementById('cd'),t=Date.parse(c.getAttribute('data-event')||'');if(t>Date.now()){{var c2=d.getElementById('cd2');c.hidden=c2.hidden=false;var n=c.querySelectorAll('b'),n2=c2.querySelectorAll('b'),k=function(){{var r=Math.max(0,Math.floor((t-Date.now())/1000));[Math.floor(r/86400),Math.floor(r/3600)%24,Math.floor(r/60)%60,r%60].forEach(function(z,i){{n[i].textContent=n2[i].textContent=('0'+z).slice(-2)}})}};k();setInterval(k,1000)}}else{{var e0=0;try{{e0=+localStorage.getItem('fw35')}}catch(x){{}}if(!e0){{e0=Date.now()+2100000;try{{localStorage.setItem('fw35',e0)}}catch(x){{}}}}var h=q('.tm'),iv,f=function(){{var r=Math.ceil((e0-Date.now())/1000);h.forEach(function(z){{z.hidden=r<=0;var y=z.querySelectorAll('b'),g=('0'+Math.floor(r/60)).slice(-2)+('0'+r%60).slice(-2);for(var j=0;j<4;j++)y[j].textContent=g[j];z.querySelector('s').style.transform='scaleX('+r/2100+')'}});if(r<=0)clearInterval(iv)}};iv=setInterval(f,1000);f()}}
}})();
</script></body></html>'''
ty=head("You're Registered | EcomWins Free Workshop","Join the WhatsApp community to get your workshop link.",'<meta name="robots" content="noindex">')+f'''
<body>{nav}<div class="hero" style="padding-bottom:80px"><span class="tag">One last step</span><h1>You're In. Now <em>Join The WhatsApp Community</em></h1>
<p class="sub">The Zoom link, date and reminders are shared only there, so join before you close this page.</p>
<a class="btn" style="background:#128c4a;box-shadow:0 10px 28px rgba(18,140,74,.3)" href="{WA}" target="_blank" rel="noopener">Join The WhatsApp Community</a>
<div class="list"><div class="l l1"><h3>1. Join the community</h3><p>Tap the button above.</p></div><div class="l l2"><h3>2. Watch for the workshop link</h3><p>It is a live session on Zoom, in Hindi, about 2 hours.</p></div><div class="l l3"><h3>3. Keep a pen and paper ready</h3><p>The recording is not shared, so attend it live.</p></div></div></div>{foot.replace('130px','40px')}</body></html>'''
PX="""<!-- Meta Pixel -->
<script>!function(f,b,e,v,n,t,s){if(f.fbq)return;n=f.fbq=function(){n.callMethod?n.callMethod.apply(n,arguments):n.queue.push(arguments)};if(!f._fbq)f._fbq=n;n.push=n;n.loaded=!0;n.version='2.0';n.queue=[];t=b.createElement(e);t.async=!0;t.src=v;s=b.getElementsByTagName(e)[0];s.parentNode.insertBefore(t,s)}(window,document,'script','https://connect.facebook.net/en_US/fbevents.js');fbq('init','1588407769616438');fbq('track','PageView');LEAD</script>"""
LEAD="(function(){var n=performance.getEntriesByType&&performance.getEntriesByType('navigation')[0];if(!n||n.type==='navigate')fbq('track','Lead')})();"
open('landing.html','w').write(land.replace('</head>',PX.replace('LEAD','')+'</head>',1));open('thank-you.html','w').write(ty.replace('</head>',PX.replace('LEAD',LEAD)+'</head>',1))
for n in('privacy','terms'):
    s=open(f'/mnt/project-files/landing-page/policies/{n}.html').read()
    b=re.search(r'<main>([\s\S]*?)</main>',s).group(1)
    open(n+'.html','w').write(head(re.search('<title>(.*?)</title>',s).group(1).replace('&','&amp;').replace('&amp;amp;','&amp;'),'EcomWins policy')+f'<body>{nav}<section style="text-align:left;padding-top:20px"><div style="max-width:760px;margin:auto">{b}</div></section>{foot}</body></html>')
