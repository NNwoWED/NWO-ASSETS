function grad(v,colors){
 const u=Math.max(0,Math.min(.999999,v))*(colors.length-1),i=Math.floor(u),f=u-i
 return [16,8,0].map(s=>Math.round((colors[i]>>s&255)*(1-f)+(colors[i+1]>>s&255)*f))
}
function shade(d,id,col){
 const ice=col===1
 for(let i=0;i<d.length;i+=4){
  if(!d[i+3])continue
  let r=d[i],g=d[i+1],b=d[i+2],rgb
  if(id===3342){
   const v=(.25*r+.45*g+.3*b)
   let palette=ice?[0x351862,0x6940bb,0x9884f6,0xd6eaff]:[0x083f53,0x027c82,0x16cda9,0xd4ffed]
   rgb=grad(v<95?(v-46)/49/3:v<111?(1+(v-95)/16)/3:(2+(v-111)/31)/3,palette)
  }else{
   let l=.28*r+.59*g+.13*b
   if(r-b<110 && r-g<68 && b<177){
    const pal=ice?[0x0c1b37,0x233f6d,0x4f78ab,0x8db8e2,0xcbe9ff]:[0x211e46,0x434073,0x766ca7,0xaba4db,0xe2e4ff]
    rgb=grad((l-25)/155,pal)
   }else{
    const pal=ice?[0x091f4f,0x163577,0x146cce,0x43d5ff,0x8cf3ff,0xe6fbff,0xffffff]:[0x201649,0x372879,0x6956ce,0xb299fa,0xe7c3ff,0xf9f4ff,0xffffff]
    rgb=grad(l/255,pal)
   }
  }
  d.set(rgb,i)
 }
}
const fs=require('fs'),d=fs.readFileSync(0);shade(d,Number(process.argv[2]),1);process.stdout.write(d)
