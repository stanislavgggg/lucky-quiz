import sys, json
from playwright.sync_api import sync_playwright
BASE="http://localhost:4173/"
OUT="/workspace/quiz-landing/shots/"
errs=[]
def mk(p, vp=(390,844), reduced="no-preference", dsf=2):
    b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
    ctx=b.new_context(viewport={"width":vp[0],"height":vp[1]},device_scale_factor=dsf,locale="lt-LT",reduced_motion=reduced,has_touch=False)
    return b,ctx
def hook(pg,name):
    pg.on("console",lambda m: errs.append((name,m.type,m.text)) if m.type in("error","warning") and "TODO placeholders" not in m.text else None)
    pg.on("pageerror",lambda e: errs.append((name,"pageerror",str(e))))
def flow(p,name,rights,amount,prio,shots=True,vp=(390,844),reduced="no-preference",q="",pre=None):
    b,ctx=mk(p,vp,reduced); pg=ctx.new_page(); hook(pg,name)
    pg.goto(BASE+q,wait_until="domcontentloaded"); pg.wait_for_timeout(1200)
    S=lambda s: pg.screenshot(path=OUT+f"{name}-{s}.png") if shots else None
    S("01-hero")
    pg.click("#startBtn",force=True)
    pg.wait_for_selector('#goCta, [data-v="go"]',timeout=20000); pg.wait_for_timeout(500); S("02-chat-intro")
    pg.click('#goCta, [data-v="go"]',force=True)
    pg.wait_for_selector('#deck .card',timeout=20000); pg.wait_for_timeout(900); S("03-swipe")
    order=["slots","live","freespins","cashback"]
    for i,v in enumerate(order):
        like = v in rights
        if i==0:
            box=pg.locator('#deck .card').first.bounding_box()
            cx,cy=box["x"]+box["width"]/2, box["y"]+box["height"]/2
            pg.mouse.move(cx,cy); pg.mouse.down()
            sgn=1 if like else -1
            for k in range(1,9): pg.mouse.move(cx+sgn*k*10,cy+k*2)
            pg.wait_for_timeout(150); S("04-swipe-drag")
            for k in range(9,20): pg.mouse.move(cx+sgn*k*10,cy+k*2)
            pg.mouse.up()
        else:
            pg.click("#sbYes" if like else "#sbNo",force=True)
        pg.wait_for_timeout(650)
    pg.wait_for_selector(f'.chip[data-v="{amount}"]',timeout=20000); pg.wait_for_timeout(500); S("05-chat-amount")
    pg.click(f'.chip[data-v="{amount}"]',force=True)
    pg.wait_for_selector(f'.chip[data-v="{prio}"]',timeout=20000); pg.wait_for_timeout(500); S("06-chat-prio")
    pg.click(f'.chip[data-v="{prio}"]',force=True)
    pg.wait_for_selector('#s-match.on',timeout=20000); pg.wait_for_timeout(1100); S("07-matching")
    pg.wait_for_selector('#boom.on',timeout=10000); pg.wait_for_timeout(1300); S("08-its-a-match")
    pg.wait_for_selector('#s-res.on',timeout=10000); pg.wait_for_timeout(900); S("09-reveal-blurred")
    pg.click("#lockBtn",force=True); pg.wait_for_timeout(350); S("10-boom")
    pg.wait_for_timeout(1700); S("11-result-unlocked")
    if shots: pg.screenshot(path=OUT+f"{name}-12-result-full.png",full_page=True)
    info=pg.evaluate("({brand:document.getElementById('rName').textContent,pct:document.getElementById('rPct').textContent,href:document.getElementById('rCta').href,head:document.getElementById('rHead').textContent,safe:!document.getElementById('rSafe').hidden,locked:document.getElementById('rvWrap').classList.contains('locked'),sw:document.documentElement.scrollWidth,cw:innerWidth,dl:window.dataLayer.map(x=>x.event+(x.event=='swipe'?':'+x.card+':'+x.liked:''))})")
    print(name,json.dumps(info,ensure_ascii=False)); sys.stdout.flush()
    return b,pg
with sync_playwright() as p:
    b,pg=flow(p,"pike",{"cashback"},"20","safety",q="?utm_source=telegram&utm_campaign=lg_welcome&eid=abc123&evil=1")
    pg.click("#altBtn",force=True); pg.wait_for_timeout(500); pg.screenshot(path=OUT+"pike-13-runnerup.png"); print("alt:",pg.evaluate("document.getElementById('rName').textContent"),pg.evaluate("document.getElementById('rPct').textContent"))
    # returning visitor (already revealed) + countdown
    pg.reload(wait_until="domcontentloaded"); pg.wait_for_timeout(900)
    print("returning:",pg.evaluate("[document.getElementById('s-res').classList.contains('on'),document.getElementById('rvWrap').classList.contains('locked'),document.getElementById('cdH').textContent+':'+document.getElementById('cdM').textContent]"))
    pg.evaluate("localStorage.setItem('lgq_v2_first', String(Date.now()-25*3600*1000))"); pg.reload(wait_until="domcontentloaded"); pg.wait_for_timeout(800)
    pg.screenshot(path=OUT+"expired-390-result.png"); b.close()
    b,pg=flow(p,"taboobet",{"live"},"50","bigbonus"); b.close()
    b,pg=flow(p,"fox",{"slots"},"20","spins"); b.close()
    b,pg=flow(p,"desktop",{"slots","freespins"},"20","spins",vp=(1440,900),shots=False)
    pg.screenshot(path=OUT+"desktop-1440-result.png"); b.close()
    b,ctx=mk(p,(1440,900)); pg=ctx.new_page(); pg.goto(BASE,wait_until="domcontentloaded"); pg.wait_for_timeout(1200); pg.screenshot(path=OUT+"desktop-1440-hero.png"); b.close()
    for w,h in [(375,667),(430,932)]:
        b,pg=flow(p,f"m{w}",{"freespins"},"10","spins",shots=False,vp=(w,h)); pg.screenshot(path=OUT+f"mobile-{w}x{h}-result.png",full_page=True); b.close()
    b,pg=flow(p,"reduced",{"slots"},"10","fast",shots=False,reduced="reduce"); b.close()
    # fallback: assets blocked -> SVG mascot / emoji, flow still works
    b,ctx=mk(p); ctx.route("**/assets/**",lambda r:r.abort()); pg=ctx.new_page()
    pg.goto(BASE,wait_until="domcontentloaded"); pg.wait_for_timeout(1200); pg.screenshot(path=OUT+"fallback-no-assets-hero.png")
    print("fallback hero card hidden:",pg.evaluate("document.getElementById('heroCard').hidden"),"svg shown:",pg.evaluate("getComputedStyle(document.getElementById('heroMas')).display"))
    b.close()
print("ERRORS:",errs)
