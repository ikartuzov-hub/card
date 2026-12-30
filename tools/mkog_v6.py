from playwright.sync_api import sync_playwright
T={'ru':('Мадейра.<br>Малый бизнес<br>и идеи будущего','Игорь Картузов · SeedWave.pt',69),
   'pt':('Madeira.<br>Pequenas empresas<br>e ideias de futuro','Igor Kartuzov · SeedWave.pt',63),
   'en':('Madeira.<br>Small business<br>and future ideas','Igor Kartuzov · SeedWave.pt',69),
   'es':('Madeira.<br>Pequeñas empresas<br>e ideas de futuro','Igor Kartuzov · SeedWave.pt',63),
   'de':('Madeira.<br>Kleine Betriebe<br>und Zukunftsideen','Igor Kartuzov · SeedWave.pt',63)}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files']); pg=b.new_page(viewport={'width':1200,'height':630})
    for k,(t,n,fs) in T.items():
        open('og6.html','w',encoding='utf-8').write(f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;position:relative;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff}}
        .l{{position:absolute;left:0;top:0}}.r{{position:absolute;left:746px;top:0}}.s{{position:absolute;left:0;top:0;width:746px;height:630px;-webkit-mask:linear-gradient(90deg,#000 70%,transparent);background:linear-gradient(180deg,rgba(8,18,38,.45) 0,rgba(8,18,38,.18) 50%,rgba(8,18,38,0) 62%,rgba(8,18,38,0) 82%,rgba(8,18,38,.55) 100%)}}
        h1{{position:absolute;left:44px;top:40px;font-size:{fs}px;line-height:1.15;font-weight:800;letter-spacing:-1px;white-space:nowrap;text-shadow:0 2px 16px rgba(0,0,0,.4)}}
        .f{{position:absolute;left:44px;bottom:26px;font-size:25px;font-weight:700}}</style>
        <img class=l src=full.png><div class=s></div><h1>{t}</h1><div class=f>{n}</div>''')
        pg.goto('file:///home/claude/exp/og6.html'); pg.wait_for_timeout(500); pg.screenshot(path=f'og6_{k}.png')
    b.close()
