"""Finalize the canonical named loot and the server catalogue after verified NWO-ASSETS imports."""
from pathlib import Path
import re
import xml.etree.ElementTree as ET
from nwoassets.properties import read_otb_items, flag_names

assets = Path.cwd()
server = assets.parent / 'Server-Data-Nwo/data'
items_path = assets/'assets/items/items.xml'
raw = items_path.read_bytes()
text = raw.decode('utf8')
eol = '\r\n' if b'\r\n' in raw else '\n'
text = text.replace('\r\n','\n')
names = {27503:'Iwa Headband',27504:'Earthbound Staff',27505:"Red Wanderer's Hat",27506:'Lizard Claw',27507:'Magma Fragment',27508:'Crimson Shard',27509:'Volcanic Core',27511:'Dread Mask',27781:'Fighter Tails',27782:"Wanderer's Hat",27783:'Honey Pot'}
old = ET.fromstring(raw)
for sid,name in names.items():
    pattern = re.compile(r'<item\b[^>]*\bid="'+str(sid)+r'"[^>]*>')
    m, = pattern.finditer(text)
    opening = re.sub(r'\bname="[^"]*"',lambda _:f'name="{name}"',m[0])
    if sid in (27781,27783):
        plural = 'Honey Pots' if sid == 27783 else 'Fighter Tails'
        opening = re.sub(r'\bplural="[^"]*"',lambda _:f'plural="{plural}"',opening)
    text = text[:m.start()]+opening+text[m.end():]
idx = text.index('\t<item id="24347"')
assert not re.search(r'<item\s+id="24345"',text)
glove = re.search(r'\t<item id="24282".*?</item>\n',text,re.S)[0]
glove = glove.replace('24282','24345').replace('Desert Ronin Gloves','Iwa Gloves').replace('key="attack" value="500"','key="attack" value="1000"').replace('key="penetration" value="200"','key="penetration" value="400"')
text = text[:idx]+glove+text[idx:]
# The seventeen mapped staircases use the native north (extended) floor change.
assert not re.search(r'<item\s+id="25327"',text)
stairs='\t<item id="25327" name="Stairs">\n\t\t<attribute key="floorchange" value="northex" />\n\t</item>\n'
text=text.replace('</items>',stairs+'</items>')
new=ET.fromstring(text.encode('utf8')); assert len(new)==len(old)+2
for elem in old.findall('item'):
    if elem.get('id') and int(elem.get('id')) in names:
        sid = elem.get('id');after=new.find(f"item[@id='{sid}']")
        assert after.get('name')==names[int(sid)]
        assert [e.attrib for e in after]==[e.attrib for e in elem]
items_path.write_bytes(text.replace('\n',eol).encode('utf8'))

# The tests for this batch use identifiers and exports from the canonical DAT/OTB.
# Only named rows in the three shipped catalogue tables are updated.
equipment={24345:'Right-Hand',24347:'Head',24348:'Body',24349:'Legs',24350:'Feet',24306:'Necklace',24308:'Ring'}
mobs=set()
for f in (server/'monster/Iwagakure').glob('*.xml'):
    mobs.update(int(x.get('id')) for x in ET.parse(f).findall('loot/item') if x.get('id'))
targets=mobs|equipment.keys()
items={int(e.get('id')):e for e in new.findall('item') if e.get('id') and int(e.get('id')) in targets}
assert set(items)==targets
otb=read_otb_items(assets/'assets/items/items.otb')
catalog=server/'generated/items.lua'
src=catalog.read_bytes()
s=src.decode('latin1').replace('\r\n','\n')
def q(value):
    return '"'+value.replace('\\','\\\\').replace('"','\\"')+'"'
def block_rows(section):
    pattern=r'(^'+section+r' = \{\n)(.*?)(^\})'
    m=re.search(pattern,s,re.S|re.M);assert m
    return m
oldbycid=block_rows('ITEMS_BYCID')[2]
oldbysid=block_rows('ITEMS_BYSERVERID')[2]
def oldrow(section,idx):
    m=re.search(r'^\['+str(idx)+r'\] = \{(.*)\},$',section,re.M);return m[1] if m else ''
def fields(row):
    return {m[1]:m[2] for m in re.finditer(r'\b(\w+) = ("(?:\\.|[^"\\])*"|[\w.-]+),',row)}
rows={'ITEMS_BYCID':{},'ITEMS_BYNAME':{},'ITEMS_BYSERVERID':{}}
ids={k:set() for k in rows}
old_names=set()
for sid,element in sorted(items.items()):
    cid=otb[sid]['client_id'];name=element.get('name');orig=fields(oldrow(oldbysid,sid) or oldrow(oldbycid,cid))
    if orig.get('name') and orig['name']!='""':
        old_names.add(orig['name'].lower())
    attrs={k:v for k,v in orig.items() if k not in ('category','name','serverid','clientid')}
    for leaf in element:
        k=leaf.get('key');v=leaf.get('value')
        if k=='market' and v=='1':attrs['market']='true'
        if k in {'attack','penetration','armor','speed','classe','defense','healthGain','healthTicks','manaGain','manaTicks'} and int(v)>0:attrs[k]=str(int(v))
    if 'stackable' in flag_names(otb[sid]['flags']):attrs['stackable']='true'
    category=equipment.get(sid,orig.get('category','"Generic"').strip('"'))
    if sid in equipment:attrs['minRequiredLevel']='100'
    if sid in mobs:attrs['quickloot']='true'
    if sid==27507:category='Generic'
    extra=''.join(f'{k} = {v}, ' for k,v in attrs.items())
    for section,key,data in [('ITEMS_BYCID',str(cid),f'name = {q(name)}, serverid = {sid}, '),('ITEMS_BYNAME',q(name.lower()),f'clientid = {cid}, serverid = {sid}, '),('ITEMS_BYSERVERID',str(sid),f'name = {q(name)}, clientid = {cid}, ')]:
        ids[section].add(key);rows[section][key]=f'[{key}] = {{'+data+f'category = {q(category)}, '+extra+'},'
for section,data in rows.items():
    m=block_rows(section);lines=m[2].splitlines();index=set();out=[]
    for line in lines:
        entry=re.match(r'^\[(.+?)\] = ',line)
        if not entry:out.append(line);continue
        k=entry[1]
        if k in data:
            if k not in index:out.append(data[k]);index.add(k)
        elif section=='ITEMS_BYNAME' and k in old_names and fields(line).get('serverid','-1').isdigit() and int(fields(line)['serverid']) in targets:
            continue
        else:out.append(line)
    out.extend(v for k,v in data.items() if k not in index)
    s=s[:m.start(2)]+'\n'.join(out)+'\n'+s[m.end(2):]
catalog.write_bytes((s.replace('\n','\r\n') if b'\r\n' in src else s).encode('latin1'))
print('Updated canonical XML and shipped catalogue for',len(targets),'items')
