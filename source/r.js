// Turns the SVG files into PNG files.
const {chromium}=require('playwright');const R=require('path').join(__dirname,'..')+'/';
(async()=>{const b=await chromium.launch();
for(const[n,w,h,s,o]of[['profile/images/banner',1280,320,2],['logo/social-preview',1280,640,1],['logo/lfmsoftware-icon',512,512,1],['logo/lfmsoftware-icon-square',512,512,2]]){
const p=await b.newPage({viewport:{width:w,height:h},deviceScaleFactor:s});await p.goto('file://'+R+n+'.svg');await p.screenshot({path:R+n+'.png',omitBackground:true})}
await b.close()})()
