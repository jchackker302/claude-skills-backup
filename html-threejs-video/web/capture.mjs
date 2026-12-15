import puppeteer from 'puppeteer-core';
import {spawn} from 'child_process';
import fs from 'fs';
const [,, mode, a, b] = process.argv; // mode: shots "t1,t2,.." | video out.mp4
const browser = await puppeteer.launch({
  executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe', headless: 'new',
  args: ['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--enable-webgl'],
  defaultViewport: {width:1920,height:1080,deviceScaleFactor:1}});
const page = await browser.newPage();
page.on('console', m => console.log('page:', m.text()));
page.on('pageerror', e => console.log('pageerror:', e.message));
await page.goto('http://localhost:8765/index.html?capture=1'+(process.env.KINETIC?'&kinetic=1':''));
await page.waitForFunction('window.ready===true', {timeout: 60000});
if (mode === 'shots') {
  for (const t of a.split(',')) {
    await page.evaluate(t => window.renderAt(t), parseFloat(t));
    await page.screenshot({path: `shot_${t}.png`});
  }
} else {
  const out = a, FPS = 30, N = 900;
  const ff = spawn('ffmpeg', ['-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-c:v','libx264','-crf','16','-pix_fmt','yuv420p',out], {stdio:['pipe','inherit','inherit']});
  const t0 = Date.now();
  for (let i = 0; i < N; i++) {
    await page.evaluate(t => window.renderAt(t), i / FPS);
    const buf = await page.screenshot({type:'jpeg', quality:96});
    if (!ff.stdin.write(buf)) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 60 === 0) console.log('frame', i, ((Date.now()-t0)/1000).toFixed(0)+'s');
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
await browser.close();
