const arc={'000884':0x285599,'1031ce':0x4ca9e7,'421000':0x3279b8,'6b3100':0x66c7f3,'7b4a00':0x96e3ff,bd7318:0xd0f7ff,e79c6b:0xf6fdff};
function tint(id,n,source){
 const d=source.data,w=source.width,h=source.height;
 const key=i=>(d[4*i]<<16)+(d[4*i+1]<<8)+d[4*i+2], set=(i,c)=>{d[4*i]=c>>16;d[4*i+1]=c>>8&255;d[4*i+2]=c&255};
 if(id===3512){
  if(n<3||n>11)return;
  let seen=new Uint8Array(w*h);
  for(let i=0;i<w*h;i++){
   if(seen[i]||key(i)!==0x972039)continue;
   let group=[i];seen[i]=1;
   for(let j=0;j<group.length;j++)for(let k of [-w-1,-w,-w+1,-1,1,w-1,w,w+1]){
    const u=group[j]+k;if(!seen[u]&&key(u)===0x972039){group.push(u);seen[u]=1}
   }
   if(group.length>=38)for(let p of group){
    let edge=[-1,1,-w,w].some(off=>key(p+off)!==0x972039&&!seen[p+off]);
    set(p,edge?0x51b1ef:0xb2f4ff)
   }
  }
  for(let i=0;i<w*h;i++)if([0xcecece,0xd2d2d2].includes(key(i)))set(i,0x98dafe)
  return
 }
 const ramp=(t,colors)=>{
   const u=Math.min(.999999,Math.max(0,t))*(colors.length-1),j=Math.floor(u),a=colors[j],b=colors[j+1];
   return [16,8,0].reduce((c,s)=>c*256+Math.round(((a>>s)&255)*(1-u+j)+((b>>s)&255)*(u-j)),0)
 }
 for(let i=0;i<w*h;i++){
  if(!d[4*i+3])continue;
  const c=key(i),r=d[i*4],g=d[i*4+1],b=d[i*4+2],l=(Math.min(r,g,b)+Math.max(r,g,b))/510;
  if(id===3509||id===3510){const a=arc[c.toString(16).padStart(6,'0')];if(n&&a)set(i,a);continue}
  if(id===14||id===848) set(i,ramp((l-.43)/.57,[0x3469a1,0x71bcf5,0xa1d7ff,0xc9ecff,0xfbffff]))
  if(id===4)set(i,ramp(l,[0x195393,0x49c6ef,0xc2f5ff,0xffffff]))
  if(id===772)set(i,ramp(l,[0x081730,0x279be8,0xc1f8ff,0xe2f7ff,0xffffff]))
  if(id===1006)set(i,ramp(l,[0x102d52,0x2955ac,0x4097ec,0x70cdff,0xbdefff]))
  if(id===1144)set(i,ramp(l,[0x102c57,0x2a7ab3,0x54bbef,0x8fdfff,0xf5ffff]))
  if([2009,2010,2013].includes(id))set(i,ramp(l,[0x19315c,0x426cbb,0x86bef9,0xd6f7ff,0xffffff]))
  if(id===3044)set(i,ramp((l-.82)/.095,[0x3685ca,0x5cbbfb,0xa2edff,0xeeffff]))
 }
}

const fs=require('fs'),[id,w,h,frames]=process.argv.slice(1).map(Number),d=fs.readFileSync(0)
for(let n=0;n<frames;n++){
 const data=d.subarray(n*w*h*4,(n+1)*w*h*4)
 tint(id>=1005&&id<=1008?1006:id,n,{width:w,height:h,data})
}
process.stdout.write(d)