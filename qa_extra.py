# quick supplementary QA: asset-fallback, top-of-result shots (cutout peeking), one full flow console-error check
import sys
sys.argv=["x"]
src=open("/workspace/quiz-landing/qa.py").read().split("with sync_playwright() as p:")[0]
exec(src)
with sync_playwright() as p:
    b,ctx=mk(p); ctx.route("**/assets/**",lambda r:r.abort()); pg=ctx.new_page(); hook(pg,"fallback")
    pg.goto(BASE,wait_until="domcontentloaded"); pg.wait_for_timeout(1200); pg.screenshot(path=OUT+"fallback-no-assets-hero.png")
    print("fallback: heroCard hidden =",pg.evaluate("document.getElementById('heroCard').hidden"),"| svg mascot display =",pg.evaluate("getComputedStyle(document.getElementById('heroMas')).display"))
    b.close()
    for nm,ans,pref in [("pike",{"pref":"cashback","likes":["cashback"],"amount":"20","prio":"safety"},"pike"),("fox",{"pref":"slots","likes":["slots"],"amount":"20","prio":"spins"},"fox")]:
        b,ctx=mk(p); pg=ctx.new_page(); hook(pg,nm)
        import json
        pg.goto(BASE,wait_until="domcontentloaded")
        pg.evaluate("a=>{localStorage.setItem('lgq_v2_answers',JSON.stringify(a));localStorage.setItem('lgq_v2_revealed','1')}",ans)
        pg.reload(wait_until="domcontentloaded"); pg.wait_for_timeout(1800); pg.evaluate("scrollTo(0,0)"); pg.wait_for_timeout(200)
        pg.screenshot(path=OUT+f"{nm}-11b-result-top-cutout.png"); b.close()
    b,pg=flow(p,"errcheck",{"cashback"},"20","safety",shots=False); b.close()
print("ERRORS:",errs)
