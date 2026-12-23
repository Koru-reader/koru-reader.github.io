import os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
REL = 'https://github.com/Koru-reader/koru-reader.github.io/releases'
NAV = [('./#reader', 'Reader'), ('studio.html', 'Studio'), ('join.html', 'Join the team'), ('./#download', 'Download')]
def page(title, desc, cur, body):
    links = ''.join(f'<a href="{u}"{" aria-current=page" if u == cur else ""}>{n}</a>' for u, n in NAV)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#07081a">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<link rel="icon" href="icon.svg">
<link rel="stylesheet" href="style.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="orbs" aria-hidden="true"><i></i><i></i><i></i></div>
<div class="wrap"><nav aria-label="Main"><a class="logo" href="./"><img src="icon.svg" alt="" width="36" height="36">KORU</a>{links}</nav></div>
<main id="main"><div class="wrap">
{body}
</div></main>
<footer><div class="wrap"><nav aria-label="Footer"><a href="./">Home</a><a href="studio.html">Studio</a><a href="join.html">Join the team</a><a href="help.html">Install and safety</a><a href="./#sources">Sources and rights</a><a href="privacy.html">Privacy</a><a href="terms.html">Terms</a></nav>
Koru Reader is a third-party reader. It displays content from third-party sites and doesn't host, upload or own the series it displays from them. All series, artwork and names belong to their creators and rights holders.<p>Visits and downloads from this site are counted once a day per browser, through the free counter Abacus. No cookies.</p></div></footer>
<script src="app.js" defer></script>
</body>
</html>
'''
WI = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M3 5.5 10.5 4.4v7.1H3zm8.5-1.2L21 3v8.5h-9.5zM3 12.5h7.5v7.1L3 18.5zm8.5 0H21V21l-9.5-1.3z"/></svg>'
AN = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M7.2 9.2 5.5 6.3l.9-.5 1.7 3a9.6 9.6 0 0 1 7.8 0l1.7-3 .9.5-1.7 2.9A8.4 8.4 0 0 1 21 16H3a8.4 8.4 0 0 1 4.2-6.8ZM8 13.4a1 1 0 1 0 0-2 1 1 0 0 0 0 2Zm8 0a1 1 0 1 0 0-2 1 1 0 0 0 0 2Z"/></svg>'
PEN = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="m4 20 1-5L16 4l4 4L9 19z"/></svg>'
win = lambda c='main': f'<a class="btn {c}" data-dl="win" href="{REL}/download/v2.4.1/Koru-Setup-2.4.1.exe">{WI}<span>Download for Windows<small>Version 2.4.1</small></span></a>'
apk = lambda c='': f'<a class="btn {c}" data-dl="android" href="{REL}/latest/download/Koru.apk">{AN}<span>Download for Android<small>APK file</small></span></a>'
stu = lambda: f'<a class="btn" data-dl="studio" href="{REL}/download/studio-v1.0.14/Koru-Studio-Setup-1.0.14.exe">{PEN}<span>Download Studio<small>Version 1.0.14, for Windows</small></span></a>'
shot = lambda f, alt, lazy=' loading="lazy"': f'<div class="win"><img src="img/{f}.webp" width="1440" height="900" alt="{alt}"{lazy}></div>'
has = lambda f: os.path.exists(f'img/{f}.webp')
phone = lambda f, alt, c='': f'<div class="phone{c}"><img src="img/{f}.webp" width="720" height="1640" loading="lazy" alt="{alt}"></div>'
SRC = ['Asura Scans', 'Vortex Scans', 'Flame Comics', 'MangaDex', 'WEBTOON', 'Weeb Central', 'Thunder Scans', 'Madara Scans', 'King of Shojo', 'Violet Scans', 'Rokari Comics', 'Lagoon Scans', 'Drake Scans', 'Elf Toon', 'MangaBuddy (Comizy)', 'Hive Toons', 'Qi Scans', 'Nyx Scans', 'MangaPill', 'MangaRead', 'ManhuaPlus', 'Comic Fury', 'Pepper &amp; Carrot']
AND = [(f, a) for f, a in [('a-library', 'The library in Koru on Android'), ('a-explore', 'Browsing a source in Koru on Android'), ('a-series', 'A series page in Koru on Android'), ('a-search', 'Searching in Koru on Android')] if has(f)][:3]
phones = f'''<section><div class="mid"><h2>Made for your phone too</h2><p class="mu">A real Android app with its own layout, not a shrunk desktop.</p></div><div class="phones">{''.join(phone(f, a) for f, a in AND)}</div></section>''' if AND else ''
friends = shot('chat', 'A direct chat with a friend') if has('chat') else f'<div class="phones">{phone("a-friends", "The friends list on Android, with made-up people", " one")}</div>'
index = page('Koru: manga and manhwa reader for Windows and Android', 'Koru keeps every manga, manhwa and webtoon you read in one library, from many sources, on Windows and Android.', './', f'''
<header class="hero" id="reader"><h1>All your manga.<br><span class="grad">One library.</span></h1><p>Koru is a comic, manga and manhwa reader for Windows and Android. Everything you read, in one place.</p><div class="cta">{win()}{apk()}</div><dl class="counts" aria-label="Koru in numbers"><div hidden><dt>visits</dt><dd data-count="visits"></dd></div><div hidden><dt>downloads</dt><dd data-count="downloads"></dd></div></dl>{shot('library', 'The Koru library: continue reading, and the series read in November', '')}</header>
<section id="about" class="mid" style="margin:0"><h2>What Koru is</h2><p class="mu" style="max-width:720px;margin:16px auto">Koru is a comic, manga and manhwa reader. It lets you read from your favourite scanlation groups and other sources:</p><ul class="chips" style="justify-content:center;max-width:860px;margin:22px auto" aria-label="Sources">{''.join(f'<li>{s}</li>' for s in SRC)}<li><b>+ ones you add</b></li></ul><p class="mu" style="max-width:720px;margin:16px auto">Koru doesn't own, or claim any rights to, series, writing or artwork that isn't published by Koru. They belong to their creators and rights holders. <a href="#sources">More about this</a></p></section>
<section><div class="two"><div><h2>Search every source at once</h2><p class="mu">Type a title once. Koru asks all its sources together, and shows the same series as one card with every place it's on.</p></div>{shot('search', 'Search results for one word, from all the sources')}</div></section>
<section><div class="two flip">{shot('explore', 'Browsing the popular series on one source')}<div><h2>Browse, then just read</h2><ul class="ticks"><li><b>Long strip, pages or panel by panel</b>, left to right or right to left.</li><li><b>Picks up where you stopped</b>, down to the page.</li><li><b>Save chapters</b> and read them offline.</li><li><b>New chapters</b> of your favourites are marked for you.</li></ul></div></div></section>
<section><div class="two"><div><h2>See your whole month</h2><p class="mu">Reading time, chapters, streaks and your top series, counted only while you're actually reading. Koru Wrapped turns a month or a year into a picture to share.</p></div>{shot('stats', 'Reading stats for November: 17 hours 19 minutes, 201 chapters, 18 series')}</div></section>
<section><div class="two flip">{shot('looks', 'The look settings: styles, colours, glass and wallpaper')}<div><h2>Make it yours</h2><p class="mu">Glass or plain, any colours you like, your own wallpaper, and ready-made looks. Every change shows right away.</p></div></div></section>
<section><div class="two"><div><h2>Read with friends</h2><p class="mu">Add friends by name, message them, and read together: their Koru follows your page as you scroll. This part needs a GitHub sign-in. Reading doesn't need an account.</p></div>{friends}</div></section>
{phones}
<section id="download"><h2>Get Koru</h2><div class="cards"><div class="card glass"><h3>Koru Reader for Windows</h3><p>Windows 10 or 11. The installer isn't signed, so Windows may ask before it opens (<a href="help.html#windows">how to install</a>). Koru checks for its own updates after that.</p>{win()}</div><div class="card glass"><h3>Koru Reader for Android</h3><p>Android 8 or newer. Open the file on your phone, and allow installing from your browser when it asks.</p>{apk('main')}</div><div class="card glass"><h3>Koru Studio for Windows</h3><p data-when="studio" data-ready="For people who make comics: draw, look after your series and publish. Windows 10 or 11.">For people who make comics. It's still being finished. The download appears here when it's out.</p>{stu()}</div></div></section>
<section id="sources"><div class="note glass"><h2 style="font-size:28px">Where the comics come from</h2><p class="mu">Koru Reader is a third-party reader. It displays content from third-party sites. It doesn't host, upload or own the series it displays from them. All series, artwork and names belong to their creators and rights holders, and Koru isn't affiliated with those sites. Chapters a site marks as paid or locked stay locked. Sites change, so some may be down or missing at times. The screenshots on this page show the app with series from those sites.</p><p class="mu">Please support creators and official releases where you can.</p><p class="mu">Are you a rights holder and want something changed or removed? Write to <a href="mailto:koru.support@gmail.com?subject=Koru%20rights">koru.support@gmail.com</a>. Say which series, where in Koru you saw it, and what you would like done.</p></div></section>
<section><div class="note glass" style="text-align:center;padding:44px 24px"><h2>Help run Koru</h2><p class="mu" style="max-width:560px;margin:12px auto 22px">Koru is young and growing. See the volunteer roles on the team, and what each one does.</p><a class="btn" href="join.html">Join the Koru team</a></div></section>''')
studio = page('Koru Studio: make and publish comics', 'Koru Studio is the Windows app for people who make comics and want to publish them in Koru Reader.', 'studio.html', f'''
<header class="hero"><h1>Koru <span class="grad">Studio</span></h1><p data-when="studio" data-ready="The Windows app for people who make comics: draw them, look after your series, and publish to Koru Reader.">The Windows app for people who make comics. Free to use and free to publish.</p><div class="cta">{stu()}</div></header>
<section class="prose"><h2>What it's for</h2><ul class="ticks"><li><b>Forge</b>, a place to draw: layers, brushes, panels, speech bubbles, long strips or pages.</li><li><b>Your works</b>: series, chapters, covers and where each one stands.</li><li><b>Submissions</b>: send a series to be reviewed by the Koru team.</li><li><b>Your page</b>: a creator page readers can open and subscribe to.</li><li><b>Numbers</b>: views and finished chapters for your own works.</li></ul><h2>What isn't open</h2><p class="mu">Payments, payouts and signed agreements aren't open. Koru Originals is locked. Please don't send work or contracts for them.</p></section>''')
R = [('Community Administrator', 'Keeps the community running day to day', ['Welcome people and answer questions', 'Plan community posts and small events', 'Spot problems early and pass them on'], ['Clear, friendly writing', 'Calm under pressure', 'Knows the Koru Reader app']),
     ('Content Reviewer', 'Reads what creators submit', ['Read submitted chapters and check them against the guidelines', 'Write short, useful feedback', 'Flag rights or safety worries to the right person'], ['Reads a lot of comics', 'Fair and consistent', 'Good attention to detail']),
     ('Publishing Assistant', 'Gets approved work ready', ['Check covers, titles, pages and order', 'Prepare release times', 'Report broken chapters'], ['Organised', 'Comfortable with files and images', 'Finishes checklists']),
     ('Creator Relations Assistant', 'Helps people who make comics', ["Answer creators' questions", 'Explain how Studio works', 'Pass feedback to the team'], ['Patient and clear', 'Understands how comics are made', 'Keeps private things private']),
     ('Moderation Assistant', 'Keeps chat and reports in order', ['Look at reports and follow the guidelines', 'Write down what was decided and why', 'Pass on anything serious at once'], ['Level-headed', 'Consistent', 'Handles upsetting content safely, and can say no to it']),
     ('Technical Support Assistant', 'Helps when something breaks', ['Help people install and update', 'Repeat a problem and write it down clearly', 'Test fixes'], ['Windows or Android know-how', 'Clear instructions', 'Curious about why things break']),
     ('Social Media Manager', 'Tells people about Koru', ['Plan and write posts', 'Make simple pictures and clips', 'Answer comments'], ['Writes well', 'Basic design or video', 'Knows the manga community']),
     ('Rights and Documentation Assistant', 'Keeps records straight', ['File rights records and check what is missing', 'Keep guides up to date', 'Help with takedown requests'], ['Careful', 'Good at filing and wording', "Asks when unsure: it isn't legal advice"])]
ul = lambda x: '<ul>' + ''.join(f'<li>{i}</li>' for i in x) + '</ul>'
roles = '\n'.join(f'<details class="role glass"><summary>{n}<span>{s}</span></summary><div><b>You would</b>{ul(d)}<b>Useful to have</b>{ul(k)}</div></details>' for n, s, d, k in R)
join = page('Join the Koru team', 'Volunteer roles on the Koru team: what each one does, how people are chosen, and what to know first.', 'join.html', f'''
<header class="hero"><h1>Join the <span class="grad">Koru team</span></h1><p>Koru is a young manga reader finding its audience. We're building a small, reliable team to help run, check and grow it.</p><span class="tag">Applications are open</span><p style="margin-top:22px"><a class="btn main" href="apply.html">Apply now</a></p></header>
<div class="note glass"><h3>This is unpaid</h3><p class="mu">Team members take part as volunteers. There is no salary, no share of advertising money, no creator payout, and no promise of a job or of payment later. Paid roles might be looked at one day, only if Koru has a steady audience, sustainable income and approved payments. Koru Originals is locked, and opening it wouldn't mean team members get paid.</p></div>
<section><h2>The roles</h2><p class="mu">A role doesn't come with every permission that could go with it. Access is added step by step.</p><div class="roles">{roles}</div></section>
<section class="prose" style="padding-top:0"><h2>Who can take part</h2><ul class="mu"><li>You're 18 or over.</li><li>You can give some hours most weeks, and say so when you can't.</li><li>You keep private things private, and you treat people well.</li><li>You're allowed to volunteer where you live.</li></ul>
<h2>How people are chosen</h2><p class="mu">Everyone is looked at the same way, by people. A score never decides on its own. We look at reliability, communication, relevant skills, availability, professional conduct, confidentiality, finishing what you're given, and understanding how early Koru still is.</p>
<h2>How it works</h2><ol class="steps"><li><b>Apply</b> with a short form.</li><li><b>Review.</b> Someone on the team reads it. They may ask for more, give a small task, or ask to talk.</li><li><b>Answer.</b> Accepted, waitlisted or not this time. You can withdraw at any point.</li><li><b>Sign in.</b> If you're accepted, we send you a Team ID privately. Download <a href="studio.html">Koru Studio</a>, open it, choose Sign in with Team ID and paste it. Use it within 7 days: after that it stops working and you'd have to ask for a new one.</li><li><b>Trial period</b>, about 30 days, with a supervisor, guidelines and a checklist. Sensitive access isn't given at the start.</li><li><b>Team member</b>, if it works out for both sides. Either side can stop at any time.</li></ol>
<h2>Your information</h2><p class="mu">The form asks for your name, email, country, the role you'd like, your experience, why you want to join, and when you're free. Only the people who review applications can see it, and it's never public. We won't ask for passwords, GitHub tokens, ID documents or bank details. If anyone does, it isn't us.</p><p class="mu">More in the <a href="privacy.html">privacy page</a>. <a href="apply.html">Apply here</a>.</p></section>''')
# A Koru link's page (s/#...): what was shared is after the #, read in the browser by s/s.js. It lives one folder down, so its links go up one.
share = page('Shared from Koru', 'Open this series in Koru, a manga and manhwa reader for Windows and Android.', 's/', f'''
<section class="shared"><div class="glass"><div class="cov"><img id="fox" src="icon.svg" alt="" width="256" height="256"><img id="cover" alt="" hidden></div>
<div><h1 id="title">Shared from Koru</h1><p class="mu" id="lead">Open this series in Koru, a manga and manhwa reader for Windows and Android.</p>
<div class="cta"><a class="btn main" id="open" href="#" hidden>Open in Koru</a></div><p class="mu small" id="hint" role="status" hidden>Nothing happened? Links need Koru 2.4 or newer. Get it below, open it once, then press the button again.</p>
<h2>Don't have Koru yet?</h2><div class="cta get">{win('')}{apk()}</div><noscript><p class="mu">This page needs JavaScript to show what was shared.</p></noscript></div></div></section>''')
share = re.sub(r'(href|src)="(?!https?:|#)(?:\./)?([^"]*)"', r'\1="../\2"', share).replace('<meta name="theme-color"', '<meta name="robots" content="noindex">\n<meta name="referrer" content="no-referrer">\n<meta property="og:image" content="https://koru-reader.github.io/img/koru-icon.png">\n<meta name="theme-color"', 1).replace('<script src="../app.js" defer></script>', '<script src="../app.js" defer></script>\n<script src="s.js" defer></script>')
legal = lambda f, title, lead: page(title + ' · Koru', lead, f + '.html', f'<article class="prose legal"><h1>{title}</h1><p>{lead}</p>' + open('legal/' + f + '.txt', encoding='utf-8').read() + '</article>')
privacy = legal('privacy', 'Privacy', 'What Koru keeps, why, and what you can do about it.')
terms = legal('terms', 'Terms of use', 'The rules for using Koru.')
helpp = page('Install Koru, updates and staying safe', 'How to install Koru on Windows and Android, how updates work, and how to make sure you have the real Koru.', 'help.html', f"""
<header class="hero"><h1>Install, update, <span class="grad">stay safe</span></h1><p>How to install Koru on Windows and Android, how it keeps itself up to date, and how to tell the real Koru from a fake.</p><div class="cta">{win()}{apk()}</div></header>
<section class="prose">
<h2 id="windows">Install on Windows</h2>
<ol class="steps">
<li><b>Download</b> the Windows installer with the button above. You need Windows 10 or 11.</li>
<li><b>Open it.</b> The installer isn't signed yet, so Windows may show <i>Windows protected your PC</i>. Choose <b>More info</b>, check the app says <b>Koru</b>, then <b>Run anyway</b>.</li>
<li><b>That's it.</b> Koru installs for your Windows account and opens. Your library stays on your PC.</li>
</ol>
<h2 id="android">Install on Android</h2>
<ol class="steps">
<li><b>Download</b> the Android app (an APK file) with the button above, on your phone.</li>
<li>Your browser may say the file <i>can harm your device</i>: that's what it says about every app that isn't from a store. Choose <b>Download anyway</b>.</li>
<li><b>Open the file.</b> If Android asks, let your browser <b>install unknown apps</b> (only for this), then <b>Install</b>.</li>
<li><b>Updating by hand?</b> Install the new APK over the old one. Don't uninstall first: uninstalling deletes what Koru keeps on the phone.</li>
</ol>
<h2 id="updates">Updates</h2>
<ul class="ticks">
<li><b>Windows:</b> Koru checks for new versions by itself and asks before it installs one.</li>
<li><b>Android:</b> Koru tells you when a new version is out. <b>Update now</b> downloads it and hands it to Android's installer.</li>
<li><b>Koru Studio</b> updates itself the same way.</li>
<li>Updates only ever come from Koru's own releases. Koru never asks you to install anything from a link in a chat or an email.</li>
</ul>
<h2 id="safety">Get the real Koru</h2>
<div class="note glass"><h3>Only download Koru from this website</h3><p class="mu">The download buttons on this site are the only real ones. Koru isn't on other download sites, and copies found there may be changed or harmful. If you see Koru somewhere else, don't install it.</p></div>
<ul class="ticks">
<li><b>Koru is free.</b> Nobody should charge you money to download or unlock it.</li>
<li><b>Koins are only bought inside Koru</b>, from <b>Get Koins</b> in the app, paid through Paystack. Nobody from Koru sells Koins in chat, by email or on social media.</li>
<li><b>Koru never asks for your password</b>, a sign-in code or your card details in a message. If someone does, it isn't Koru: don't answer, and block them.</li>
<li><b>Protect your account</b> with 2-step sign-in: Settings, then Your Koru account, in Koru Reader or Koru Studio.</li>
<li><b>Your reading is yours.</b> Your library, history and stats stay on your device unless you turn on sync. Signing in is only needed for chat, friends, Koins and Studio.</li>
</ul>
<h2>Still stuck?</h2>
<p class="mu">Read the <a href="./#download">download section</a> again, or see what Koru keeps in the <a href="privacy.html">privacy notice</a>.</p>
</section>
""")
for n, t in (('index', index), ('s/index', share), ('studio', studio), ('join', join), ('privacy', privacy), ('terms', terms), ('help', helpp)):
    open(n + '.html', 'w', encoding='utf-8', newline='\n').write(t)
print('android shots:', [f for f, _ in AND], 'chat:', has('chat'))
