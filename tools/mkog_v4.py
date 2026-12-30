from playwright.sync_api import sync_playwright
T={'B':('Мадейра.<br>Малый бизнес<br>и идеи будущего')}
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--allow-file-access-from-files'])
    pg=b.new_page(viewport={'width':1200,'height':630})
    for k,t in T.items():
        h=f'''<meta charset=utf-8><style>*{{margin:0;box-sizing:border-box}}body{{width:1200px;height:630px;position:relative;overflow:hidden;font-family:Montserrat,sans-serif;color:#fff;background:#0b1626}}
        .bg{{position:absolute;inset:0;background:url(bg.png) center 62%/1240px auto}}.sh{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,18,38,.72) 0,rgba(8,18,38,.35) 52%,rgba(8,18,38,.05) 75%,rgba(8,18,38,.55) 100%)}}
        h1{{position:absolute;left:56px;top:48px;font-size:{54 if k=="A" else 64}px;line-height:1.14;font-weight:800;letter-spacing:-.5px;text-shadow:0 2px 18px rgba(0,0,0,.45)}}
        img{{position:absolute;right:52px;top:44px;width:236px;height:236px;border-radius:50%;object-fit:cover;border:5px solid #F2C879;box-shadow:0 8px 34px rgba(0,0,0,.45)}}
        .f{{position:absolute;left:56px;bottom:30px;font-size:25px;font-weight:600}}.ai{{position:absolute;right:52px;bottom:32px;font-size:17px;opacity:.85}}</style>
        <div class=bg></div><div class=sh></div><h1>{t}</h1><img src=me.jpg><div class=f>Игорь Картузов · SeedWave.pt</div><div class=ai>Остров создан с ИИ</div>'''
        open('og.html','w',encoding='utf-8').write(h); pg.goto('file:///home/claude/exp/og.html'); pg.wait_for_timeout(500); pg.screenshot(path=f'og_{k}.png')
    b.close()
