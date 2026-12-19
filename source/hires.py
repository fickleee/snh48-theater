"""Insert the verified high resolution versions of the same PBR scans."""
from core import *
import json,hashlib
def install():
 manifest=Path(__file__).with_name('surfaces.json')
 configs=json.loads(manifest.read_text(encoding='utf-8'))
 total=0
 for im in list(D.images):
  key=Path(im.filepath.replace(chr(92),'/')).name
  if im.source!='FILE' or key not in configs:continue
  record=configs[key]
  path=cache/'hires'/key
  if not path.exists():path=cache/key
  if not path.is_file() and im.packed_file and im.packed_file.size==record['size']:
   total+=1;continue
  assert path.is_file(),path
  with path.open('rb') as stream:assert hashlib.file_digest(stream,'md5').hexdigest()==record['md5'],key
  replacement=D.images.load(str(path),check_existing=False)
  replacement.colorspace_settings.name=im.colorspace_settings.name
  name=im.name
  im.user_remap(replacement)
  D.images.remove(im)
  replacement.name=name
  replacement['Source']='https://polyhaven.com/a/'+record['asset']
  replacement['Scan']=record['quality']
  total+=1
 log('Upgraded',total,'maps')

