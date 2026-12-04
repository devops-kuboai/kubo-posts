import sys,asyncio,os
from playwright.async_api import async_playwright
async def main(mode,ts,out):
    os.makedirs(out,exist_ok=True)
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--allow-file-access-from-files'])
        vp={'width':940,'height':1270} if mode=='ui' else {'width':1080,'height':1920}
        pg=await b.new_page(viewport=vp)
        await pg.goto('file:///home/claude/fus_vid/ov.html'+('#ui' if mode=='ui' else ''));await pg.wait_for_timeout(800)
        await pg.evaluate('document.fonts.ready')
        for name,t in ts:
            await pg.evaluate(f'setT({t})')
            if mode=='ui': await pg.screenshot(path=f'{out}/{name}.jpg',type='jpeg',quality=92)
            else: await pg.screenshot(path=f'{out}/{name}.png',omit_background=True)
        await b.close()
mode=sys.argv[1]
if sys.argv[2]=='all':
    fps=30;a,bb=float(sys.argv[3]),float(sys.argv[4])
    ts=[(f'f{i:05d}',i/fps) for i in range(int(a*fps),int(bb*fps))]
else: ts=[(f'k_{x}',float(x)) for x in sys.argv[2:]]
asyncio.run(main(mode,ts,'ov_'+mode))
