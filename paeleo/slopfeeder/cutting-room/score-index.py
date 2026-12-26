"""Create the copy-only export index from the web MP4 and alternate M4A.
python3 score-index.py movie.mp4 media/passenger-original.m4a score.bin
Requires ffmpeg + ffprobe. Never re-encodes either stream.
"""
from pathlib import Path
import json,struct,subprocess,sys,tempfile
movie,audio,dest=map(Path,sys.argv[1:])
def packets(src,kind):
    p=subprocess.check_output(['ffprobe','-v','error','-select_streams',kind,'-show_entries',
        'packet=stream_index,pos,size','-of','json',src])
    return [(int(t['pos']),int(t['size']),t['stream_index']) for t in json.loads(p)['packets']]
with tempfile.TemporaryDirectory() as work:
    alt=Path(work)/'alt.mp4'
    subprocess.run(['ffmpeg','-v','error','-i',movie,'-i',audio,'-map','0:v:0','-map','1:a:0',
        '-c','copy','-movflags','+faststart',alt],check=True)
    video=iter(packets(movie,'v'));score=iter(packets(audio,'a'))
    order=sorted(packets(alt,'v')+packets(alt,'a'))
    offset=order[0][0]
    with movie.open('rb') as picture,audio.open('rb') as sound,alt.open('rb') as target,dest.open('wb') as out:
        out.write(struct.pack('<II',offset,alt.stat().st_size))
        out.write(target.read(offset))
        for pos,n,track in order:
            start,size,_=next(score if track else video)
            file=sound if track else picture
            file.seek(start)
            assert offset==pos and size==n and target.read(n)==file.read(n)
            out.write(struct.pack('<Ii',start,-n if track else n))
            offset+=n
        assert offset==alt.stat().st_size
