"""Run from the cutting room with a folder of ritual/home/bet/company.m4a
(AAC copied from the 48 kHz Passenger prints). Requires FFmpeg and numpy.
Uses score.bin from score-index.py for the unchanged web picture layout.
"""
from pathlib import Path
import base64,struct,sys,subprocess,json
import numpy as np
def packets(path):
 data=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_entries','packet=pos,size,pts','-of','json',path]))['packets']
 return [(int(p['pos']),int(p['size']),int(p['pts'])) for p in data]
def build(k):
 path=Path(sys.argv[1])/(k+'.m4a')
 ref=path.read_bytes()
 src=packets(path)
 assert len(src)==7683 and src[0][2]==-1024
 parts=[];aac=[];length=0
 for i in range(11):
  f=Path('media')/(k+'-'+str(i)+'.m4a')
  seek=['-ss',str(i*16-.256)] if i else []
  subprocess.run(['ffmpeg','-v','error','-y',*seek,'-i',path,'-t','16.35','-c','copy','-avoid_negative_ts','make_zero','-use_editlist','0','-movflags','+faststart',f],check=True)
  raw=f.read_bytes()
  j=750*i-11 if i else 0
  for pos,n,pts in packets(f):
   p,size,t=src[j]
   assert n==size and raw[pos:pos+n]==ref[p:p+n]
   if j==len(aac):aac.append((pos+length,n))
   j+=1
  parts.append(len(raw));length+=len(raw)
 assert len(aac)==len(src)
 # Preserve timing, track interleave, edit lists and video byte map. Rebuild
 # the chunk offsets, audio sizes, mdat length and bitrate for this AAC.
 data=Path('score.bin').read_bytes()
 h,oldSize=struct.unpack_from('<II',data)
 header=bytearray(data[8:8+h]);new=bytearray();changes={};at=h;old=h;idx=0
 for pos,n in struct.iter_unpack('<Ii',data[8+h:]):
  changes[old]=at;old+=abs(n)
  if n<0:
   pos,size=aac[idx];idx+=1;n=-size
  new+=struct.pack('<Ii',pos,n);at+=abs(n)
 assert idx==len(aac) and old==oldSize and header[-4:]==b'mdat'
 def get(off):return struct.unpack_from('>I',header,off)[0]
 def put(off,num):struct.pack_into('>I',header,off,num)
 pos=header.rindex(b'stsz')
 assert get(pos+12)==idx
 for i,(_,size) in enumerate(aac):put(pos+16+4*i,size)
 pos=-1
 for _ in range(2):
  pos=header.index(b'stco',pos+1)
  for i in range(get(pos+8)):
   j=pos+12+4*i;put(j,changes[get(j)])
 bitrate=round(sum(v for _,v in aac)*8/163.875)
 put(header.rindex(b'btrt')+8,bitrate);put(header.rindex(b'btrt')+12,bitrate)
 for box in [b'esds']:
  a=header.rindex(box);b=ref.rindex(box)
  size=get(a-4)
  assert size==int.from_bytes(ref[b-4:b],'big')
  header[a:a+size-4]=ref[b:b+size-4]
 put(h-8,at-h+8)
 (Path('media')/(k+'.bin')).write_bytes(struct.pack('<II',h,at)+header+new)
 raw=subprocess.check_output(['ffmpeg','-v','error','-i',path,'-ac','1','-ar','48000','-f','f32le','-'])
 x=np.frombuffer(raw,'<f4')[:3933*2000].reshape(-1,2000)
 wave=(np.sqrt(np.abs(x).max(1).clip(0,1))*255).astype('uint8')
 return base64.b64encode(wave).decode()
f=Path('waves.js')
a=json.loads(f.read_text().strip().split('=',1)[1].rstrip(';'))
for k in ('ritual','home','bet','company'):a[k]=build(k)
f.write_text('const waves='+json.dumps(a,separators=(',',':'))+';\n')
