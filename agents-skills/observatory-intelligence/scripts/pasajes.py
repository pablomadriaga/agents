"""Índice de secciones. Construcción editorial y consulta local sin servicios."""
import re,json,math,unicodedata,hashlib,collections,sys
from pathlib import Path
def words(s):
 return [w for w in re.findall('[a-z0-9]+',unicodedata.normalize('NFKD',s.lower()).encode('ascii','ignore').decode()) if len(w)>2 and w not in 'las los del por con una para como que hay son este esta sus desde entre tras sin'.split()]
def sections(file,s):
 lines=s.splitlines();starts=[0]+[i for i,l in enumerate(lines) if i and re.match(r'^#{1,5} ',l)]
 seen=collections.Counter()
 for i,j in zip(starts,starts[1:]+[len(lines)]):
  if not lines[i:j]:continue
  title=lines[i].strip('# ')[:180] or Path(file).stem
  body='\n'.join(lines[i:j])
  sig=hashlib.sha256((file+'\0'+title).encode()).hexdigest()[:18];seen[sig]+=1
  yield dict(id=sig+'-'+str(seen[sig]),ruta=file,desde=i+1,hasta=j,titulo=title,tf=dict(collections.Counter(words(body)+words(title)*2)))
def search(rows,q,n=5):
 terms=set(words(q));df=collections.Counter(w for r in rows for w in terms if w in r['tf'])
 avg=sum(sum(r['tf'].values()) for r in rows)/max(len(rows),1) or 1
 top=[]
 for r in rows:
  size=sum(r['tf'].values())
  score=sum(math.log((len(rows)+1)/(df[w]+.5))*r['tf'][w]*2.2/(r['tf'][w]+1.2*(.25+.75*size/avg)) for w in terms if w in r['tf'])
  if score:top.append(dict(puntos=round(score,3),**{k:v for k,v in r.items() if k!='tf'}))
 return sorted(top,key=lambda r:(-r['puntos'],r['id']))[:n]
if __name__=='__main__':
 import sys
 if hasattr(sys.stdout,"reconfigure"): sys.stdout.reconfigure(encoding="utf-8")
 root=Path(__file__).resolve().parents[1]
 if sys.platform=='win32' and not str(root).startswith(chr(92)*2+'?'):root=Path(chr(92)*2+'?'+chr(92)+str(root))
 rows=json.loads((root/'references/pasajes.json').read_bytes())
 if sys.argv[1]=='abrir':
  r=next(r for r in rows if r['id']==sys.argv[2]);p=(root/r['ruta']).resolve()
  if not p.is_relative_to(root):raise ValueError('fuera del paquete')
  print('\n'.join(p.read_text(encoding='utf-8-sig').splitlines()[r['desde']-1:r['hasta']]))
 else:print(json.dumps(search(rows,' '.join(sys.argv[1:])),ensure_ascii=False,indent=2))
