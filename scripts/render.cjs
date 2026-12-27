// Run from the film project. Resolve dependencies from that project, not the skill.
const fs = require('node:fs')
const path = require('node:path')
const req = require('node:module').createRequire(path.resolve('package.json'))
const {bundle} = req('@remotion/bundler')
const {openBrowser, selectComposition, renderFrames, renderStill} = req('@remotion/renderer')

async function main() {
  const [entry, id, dir, factor, mode, frame] = process.argv.slice(2)
  const scale = Number(factor)
  const serveUrl = await bundle({entryPoint: path.resolve(entry)})
  const chrome = process.env.CHROME || (process.platform === 'darwin'
    ? '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome' : null)
  const opts = {
    serveUrl, timeoutInMilliseconds: 90000,
    ...(chrome ? {browserExecutable: chrome, chromeMode: 'chrome-for-testing'} : {}),
    chromiumOptions: {flags: {
      'disable-gpu': true, 'disable-partial-raster': true,
      'run-all-compositor-stages-before-draw': true,
    }},
  }
  const browser = await openBrowser('chrome', opts)
  try {
    const shared = {...opts, puppeteerInstance: browser}
    const composition = await selectComposition({...shared,id})
    const {width,height,fps,durationInFrames:count} = composition
    fs.mkdirSync(dir,{recursive:true})
    fs.writeFileSync(path.join(dir,'spec.json'),JSON.stringify({
      id, width:width*scale, height:height*scale, fps,count,
    }))
    const job = {...shared, composition, scale, imageFormat:'png'}
    if (mode === 'still') {
      await renderStill({...job,frame:Number(frame),output:path.join(dir,frame+'.png')})
    } else {
      await renderFrames({...job,outputDir:dir,concurrency:mode==='A'?2:3,
        onStart:()=>console.log(mode,count,'frames'),
        onFrameUpdate:n=>{if(n%100===0)console.log(mode,n,count)},
      })
    }
  } finally {await browser.close({silent:true})}
}
main().then(()=>process.exit(0)).catch(e=>{console.error(e);process.exit(1)})
