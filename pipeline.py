"""Generate reproducible synthetic benchmark; verify every tracked output by recomputation."""
import argparse,hashlib,json
from pathlib import Path
from src.common import audit,canonical,digest
from src.method import generate,evaluate,DESCRIPTION
ROOT=Path(__file__).resolve().parent

def outputs():
 config=json.loads((ROOT/'config.json').read_text());rows=generate(config['seed']);integrity=audit(rows);evaluation=evaluate(rows)
 source={str(p.relative_to(ROOT)):hashlib.sha256(p.read_bytes()).hexdigest() for p in [ROOT/'pipeline.py',ROOT/'config.json',*sorted((ROOT/'src').glob('*.py'))]}
 result={'schema_version':1,'data_status':'original_synthetic_fixture_only','description':DESCRIPTION,'seed':config['seed'],'manifest_audit':integrity,'data_sha256':digest(rows),'source_sha256':source,'evaluation':evaluation,'limitations':['No public biomedical dataset downloaded or trained on.','Generator labels are not clinical findings.','No clinical validity or benchmark comparison to real-data papers.']}
 report='# Verified synthetic starter benchmark\n\n'+DESCRIPTION+'\n\nOriginal synthetic fixtures only; no clinical performance.\n\n```json\n'+json.dumps(evaluation,indent=2,allow_nan=False)+'\n```\n\nSplit audit: '+json.dumps(integrity)+'\nData SHA256: '+digest(rows)+'\n'
 files={'preview.json':canonical(next(r for r in rows if r['split']=='test')),'results.json':canonical(result),'report.md':report.encode()};files['manifest.json']=canonical({p:hashlib.sha256(b).hexdigest() for p,b in files.items()});return files

def main():
 p=argparse.ArgumentParser();p.add_argument('--verify',action='store_true');args=p.parse_args();files=outputs();dest=ROOT/'results'
 if args.verify:
  for name,data in files.items():
   if not (dest/name).exists() or (dest/name).read_bytes()!=data:raise SystemExit('Verification failed: '+name)
  print('Verified all outputs by independent deterministic recomputation')
 else:
  dest.mkdir(exist_ok=True)
  for name,data in files.items():(dest/name).write_bytes(data)
  print('Generated original synthetic data, evaluated baseline and checksummed report')
if __name__=='__main__':main()
