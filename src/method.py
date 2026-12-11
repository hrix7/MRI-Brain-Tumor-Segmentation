"""Synthetic two-channel volume, validation-only threshold selection and physical volume."""
import math,random
DESCRIPTION='Original two-channel 12×12×8 phantoms; validation-selected mean-channel threshold, Dice/IoU and physical-volume error. Not BraTS data or tumor detection.'
SHAPE=(12,12,8);SPACING=(1.,1.,2.)
def voxel_volume_ml(spacing_mm):
 """Convert positive XYZ millimetre spacing to millilitres, with no assumed units."""
 if not isinstance(spacing_mm,(list,tuple)) or len(spacing_mm)!=3 or any(type(v) not in (int,float) or not math.isfinite(v) or v<=0 for v in spacing_mm):raise ValueError('Three finite positive numeric millimetre spacings required')
 volume=math.prod(spacing_mm)/1000
 if not math.isfinite(volume) or volume<=0:raise ValueError('Voxel volume must be representable in mL')
 return volume
def features(data):return [sum(data['channels'][0])/len(data['channels'][0])]
def validate(data):
 n=12*12*8
 if len(data['channels'])!=2 or any(len(c)!=n or any(type(v) not in (int,float) or not math.isfinite(v) for v in c) for c in data['channels']) or len(data['mask'])!=n or any(type(v)!=int or v not in (0,1) for v in data['mask']):raise ValueError('Two finite channels and a binary 12x12x8 mask required')
def segment(data,threshold):
 validate(data)
 if type(threshold) not in (int,float) or not math.isfinite(threshold):raise ValueError('Finite threshold required')
 return [int((a+b)/2>=threshold) for a,b in zip(*data['channels'])]
def overlap(truth,pred,voxel_ml=None):
 if voxel_ml is None:voxel_ml=voxel_volume_ml(SPACING)
 if len(truth)!=len(pred) or not truth or any(type(v)!=int or v not in (0,1) for v in truth+pred) or type(voxel_ml) not in (int,float) or not math.isfinite(voxel_ml) or voxel_ml<=0:raise ValueError('Binary matching masks and positive spacing volume required')
 a=sum(truth);b=sum(pred)
 if not all(math.isfinite(v*voxel_ml) for v in (a,b,abs(a-b))):raise ValueError('Physical volumes must be representable')
 tp=sum(x*y for x,y in zip(truth,pred));union=a+b-tp
 return {'dice':2*tp/(a+b) if a+b else 1.,'iou':tp/union if union else 1.,'reference_ml':a*voxel_ml,'predicted_ml':b*voxel_ml,'absolute_volume_error_ml':abs(a-b)*voxel_ml}
def generate(seed):
 rng=random.Random(seed);rows=[]
 for subject in range(15):
  radius=2+subject%3*.4;cx=5+rng.uniform(-1,1);cy=5+rng.uniform(-1,1);mask=[int((x-cx)**2+(y-cy)**2+((z-3.5)*1.5)**2<radius**2) for z in range(8) for y in range(12) for x in range(12)]
  channels=[[round((.65 if v else .2)+rng.gauss(0,.2),8) for v in mask] for _ in range(2)]
  rows.append({'id':f'volume-{subject}','group':f'subject-{subject}','split':['train','train','train','validation','test'][subject%5],'label':None,'data':{'channels':channels,'mask':mask}})
 return rows
def evaluate(rows):
 voxel_ml=voxel_volume_ml(SPACING)
 validation=[r for r in rows if r['split']=='validation'];candidates=[.3,.4,.5,.6,.7]
 if not validation:raise ValueError('Validation subjects required')
 scores=[sum(overlap(r['data']['mask'],segment(r['data'],t),voxel_ml)['dice'] for r in validation)/len(validation) for t in candidates];chosen=max(range(len(scores)),key=lambda i:scores[i]);threshold=candidates[chosen]
 out={'threshold':threshold,'selection_split':'validation','candidate_thresholds':candidates,'validation_mean_dice':scores,'shape_xyz':list(SHAPE),'spacing_mm':list(SPACING),'voxel_volume_ml':voxel_ml,'test_cases':[]}
 for r in rows:
  if r['split']=='test':out['test_cases'].append({'id':r['id'],**overlap(r['data']['mask'],segment(r['data'],threshold),voxel_ml)})
 return out
