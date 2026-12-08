import copy,json,tempfile,unittest
from pathlib import Path
from src.common import audit,audit_files,canonical,digest,confusion,qwk,fit,predict
from src.method import generate,evaluate,features
import pipeline
class IntegrityTests(unittest.TestCase):
 def test_group_and_duplicate_leakage(self):
  rows=generate(7);audit(rows);bad=copy.deepcopy(rows);bad[-1]['group']=bad[0]['group']
  with self.assertRaises(ValueError):audit(bad)
  bad=copy.deepcopy(rows);bad[-1]['data']=bad[0]['data']
  with self.assertRaises(ValueError):audit(bad)
 def test_metric_oracle(self):
  m=confusion([0,0,1,1],[0,1,1,1],2);self.assertEqual(m['confusion_rows_true'],[[1,1],[0,2]]);self.assertEqual(m['accuracy'],.75);self.assertAlmostEqual(m['cohens_kappa'],.5);self.assertAlmostEqual(qwk([0,0,1,1],[0,1,1,1],2),.5)
  for a,b in [([],[]),([True],[1]),([0],[2]),([0],[0,1])]:
   with self.assertRaises(ValueError):confusion(a,b,2)
 def test_determinism(self):
  self.assertEqual(generate(7),generate(7));self.assertNotEqual(digest(generate(7)),digest(generate(8)))
 def test_train_only_fit(self):
  rows=[{'split':'train','data':[0.],'label':0},{'split':'train','data':[2.],'label':1},{'split':'test','data':[1e6],'label':0}];m=fit(rows,lambda x:x,2);self.assertEqual(m['mean'],[1.]);self.assertEqual(predict(m,[2.]),1);rows[-1]['data']=[-1e6];self.assertEqual(m,fit(rows,lambda x:x,2))
 def test_file_audit(self):
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);rows=[]
   for i,s in enumerate(['train','validation','test']):
    data=str(i).encode();(root/str(i)).write_bytes(data);import hashlib
    rows.append({'id':str(i),'group':str(i),'split':s,'path':str(i),'sha256':hashlib.sha256(data).hexdigest()})
   p=root/'manifest.json';p.write_bytes(canonical(rows));self.assertEqual(audit_files(p,root)['records'],3);rows[-1]['path']='../escape';p.write_bytes(canonical(rows))
   with self.assertRaises(ValueError):audit_files(p,root)
 def test_pipeline_reproducible_and_finite(self):
  a=pipeline.outputs();b=pipeline.outputs();self.assertEqual(a,b);r=json.loads(a['results.json']);self.assertEqual(r['data_status'],'original_synthetic_fixture_only');self.assertGreater(r['manifest_audit']['groups'],5)
 def test_verify_rejects_tampering(self):
  from unittest.mock import patch
  with tempfile.TemporaryDirectory() as d:
   root=Path(d);(root/'results').mkdir();files={'report.md':b'correct'};(root/'results/report.md').write_bytes(b'wrong')
   with patch.object(pipeline,'ROOT',root),patch.object(pipeline,'outputs',return_value=files),patch('sys.argv',['pipeline.py','--verify']):
    with self.assertRaises(SystemExit):pipeline.main()
if __name__=='__main__':unittest.main()
