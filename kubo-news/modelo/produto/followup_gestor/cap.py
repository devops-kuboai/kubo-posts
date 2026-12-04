import sys,asyncio
from playwright.async_api import async_playwright
async def main(times,out,fps=None,dur=None):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        pg=await b.new_page(viewport={'width':1080,'height':1920})
        await pg.goto('file:///home/claude/fus_vid/reel.html');await pg.wait_for_timeout(800)
        await pg.evaluate('document.fonts.ready')
        if fps:
            n=int(dur*fps)
            for i in range(n):
                await pg.evaluate(f'setT({i/fps})');await pg.screenshot(path=f'{out}/f{i:05d}.jpg',type='jpeg',quality=92)
        else:
            for t in times:
                await pg.evaluate(f'setT({t})');await pg.screenshot(path=f'{out}/k_{t}.jpg',type='jpeg',quality=80)
        await b.close()
if sys.argv[1]=='keys':
    import os;os.makedirs('keys',exist_ok=True);asyncio.run(main([float(x) for x in sys.argv[2:]],'keys'))
else:
    import os;os.makedirs('frames',exist_ok=True);asyncio.run(main(None,'frames',30,float(sys.argv[2])))
