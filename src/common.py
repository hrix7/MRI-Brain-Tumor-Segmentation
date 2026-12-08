"""Dependency-free evaluation and manifest integrity, shared as standalone source copies."""
import hashlib,json,math
from pathlib import Path

def canonical(value):return (json.dumps(value,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
def digest(value):return hashlib.sha256(canonical(value)).hexdigest()
def audit(records):
 if not records:raise ValueError('Empty manifest')
 seen=set(); groups={}; payloads={}
 for r in records:
  if not isinstance(r.get('id'),str) or not r['id'] or r['id'] in seen:raise ValueError('Missing/duplicate record ID')
  seen.add(r['id']);group=r.get('group');split=r.get('split')
  if not isinstance(group,str) or not group or split not in ('train','validation','test'):raise ValueError('Group and split required')
  if group in groups and groups[group]!=split:raise ValueError('Group leakage')
  groups[group]=split;h=digest(r['data'])
  if h in payloads:raise ValueError('Duplicate payload (including within split)')
  payloads[h]=split
 if set(groups.values())!={'train','validation','test'}:raise ValueError('All three splits required')
 return {'records':len(records),'groups':len(groups),'split_records':{s:sum(r['split']==s for r in records) for s in ('train','validation','test')},'duplicate_payloads':0,'group_overlap':0}
def audit_files(manifest,root):
 """Local, authorized data only. This does not establish dataset authenticity or labels."""
 root=Path(root).resolve();records=json.loads(Path(manifest).read_text());converted=[]
 for r in records:
  rel=Path(r['path'])
  if rel.is_absolute() or '..' in rel.parts:raise ValueError('Relative safe paths required')
  p=(root/rel).resolve()
  if not p.is_relative_to(root) or not p.is_file():raise ValueError('Missing or escaped file')
  h=hashlib.sha256(p.read_bytes()).hexdigest()
  if h!=r['sha256']:raise ValueError('Checksum mismatch')
  converted.append({**r,'data':h})
 return audit(converted)
def confusion(truth,pred,k):
 if len(truth)!=len(pred) or not truth or type(k)!=int or k<2:raise ValueError('Nonempty equal labels and class count required')
 cm=[[0]*k for _ in range(k)]
 for a,b in zip(truth,pred):
  if type(a)!=int or type(b)!=int or not 0<=a<k or not 0<=b<k:raise ValueError('Integer classes required')
  cm[a][b]+=1
 n=len(truth);f=[]
 for i in range(k):
  den=sum(cm[i])+sum(row[i] for row in cm);f.append(2*cm[i][i]/den if den else None)
 pe=sum(sum(cm[i])*sum(r[i] for r in cm) for i in range(k))/n**2;acc=sum(cm[i][i] for i in range(k))/n
 return {'confusion_rows_true':cm,'accuracy':acc,'macro_f1_defined_classes':sum(x for x in f if x is not None)/sum(x is not None for x in f),'per_class_f1':f,'cohens_kappa':(acc-pe)/(1-pe) if pe<1 else None,'support':n}
def qwk(truth,pred,k):
 cm=confusion(truth,pred,k)['confusion_rows_true'];n=len(truth)
 actual=sum((i-j)**2*cm[i][j] for i in range(k) for j in range(k));expected=sum((i-j)**2*sum(cm[i])*sum(r[j] for r in cm)/n for i in range(k) for j in range(k))
 return 1-actual/expected if expected else None
def fit(rows,feature,k):
 train=[(feature(r['data']),r['label']) for r in rows if r['split']=='train']
 if not train:raise ValueError('Training data required')
 width=len(train[0][0]);x=[v for v,_ in train]
 if not width or any(len(v)!=width or any(not math.isfinite(t) for t in v) for v in x):raise ValueError('Finite consistent features required')
 mean=[sum(v[j] for v in x)/len(x) for j in range(width)];sd=[math.sqrt(sum((v[j]-mean[j])**2 for v in x)/len(x)) or 1 for j in range(width)]
 centers=[]
 for label in range(k):
  group=[v for v,y in train if y==label]
  if not group:raise ValueError('Training class absent')
  centers.append([sum((v[j]-mean[j])/sd[j] for v in group)/len(group) for j in range(width)])
 return {'mean':mean,'sd':sd,'centers':centers,'fit_split':'train'}
def predict(model,x):
 if len(x)!=len(model['mean']) or any(not math.isfinite(v) for v in x):raise ValueError('Finite matching feature vector required')
 z=[(v-a)/b for v,a,b in zip(x,model['mean'],model['sd'])]
 return min(range(len(model['centers'])),key=lambda i:sum((a-b)**2 for a,b in zip(z,model['centers'][i])))
def classify(rows,feature,k):
 model=fit(rows,feature,k);out={'model':model}
 for split in ('validation','test'):
  selected=[r for r in rows if r['split']==split];truth=[r['label'] for r in selected];pred=[predict(model,feature(r['data'])) for r in selected]
  out[split]=confusion(truth,pred,k);out[split]['quadratic_weighted_kappa']=qwk(truth,pred,k);out[split]['predictions']=pred
 return out
