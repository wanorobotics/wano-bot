// The backgrounds, with or without a picture on top.
// npm install playwright@1.62.1 && npx playwright install chromium
// node backgrounds.mjs ../backgrounds
// node backgrounds.mjs ../backgrounds ../renders/front.png   (adds the picture)
import { chromium } from "playwright";
import fs from "node:fs";
import path from "node:path";

const [out, picture] = process.argv.slice(2);
const image = picture ? `data:image/png;base64,${fs.readFileSync(picture).toString("base64")}` : "";
const SIZES = { banner: [1600, 760], social: [1200, 630], square: [1600, 1600], story: [1080, 1920], slide: [1920, 1080] };
const html = (w, h) => {
  const wide = w / h > 1.2;
  const x = wide ? 74 : 50, y = wide ? 54 : 52;
  const ring = Math.min(w, h) * (wide ? 0.8 : 0.78);
  return `<style>*{margin:0}body{width:${w}px;height:${h}px;position:relative;overflow:hidden;
    background:radial-gradient(ellipse at ${x}% ${y}%,#3a4629 0%,#202a1b 32%,#141a12 60%,#111510 85%)}
  .dots{position:absolute;width:260px;height:260px;opacity:.5;background:radial-gradient(#b9d51e 1.4px,transparent 1.4px) 0 0/16px 16px;
    -webkit-mask-image:linear-gradient(135deg,#000,transparent 75%)}
  .bar{position:absolute;left:${x + 16}%;top:-8%;width:74px;height:115%;border-radius:99px;transform:rotate(28deg);transform-origin:top;
    background:linear-gradient(#b9d51e47,#b9d51e00 80%)}
  .ring{position:absolute;width:${ring}px;height:${ring}px;left:calc(${x}% - ${ring / 2}px);top:calc(${y}% - ${ring / 2}px);border-radius:50%;
    border:1px solid #b9d51e52;background:radial-gradient(circle at 50% 28%,#bdce554d,#707f301a 66%,#a7c22e24)}
  img{position:absolute;height:${Math.round(h * (wide ? 0.9 : 0.62))}px;left:${x}%;top:${y}%;transform:translate(-50%,-50%)}</style>
  <div class="dots"></div><div class="bar"></div><div class="ring"></div>${image ? `<img src="${image}">` : ""}`;
};
fs.mkdirSync(out, { recursive: true });
const browser = await chromium.launch();
for (const [name, [w, h]] of Object.entries(SIZES)) {
  const page = await browser.newPage({ viewport: { width: w, height: h } });
  await page.setContent(html(w, h));
  await page.waitForTimeout(200);
  await page.screenshot({ path: path.join(out, `${name}.png`) });
  await page.close();
}
await browser.close();
