import unittest,math,copy
from src.method import *
class MethodTests(unittest.TestCase):
 def test_mask_metrics_and_physical_volume(self):
  r=overlap([1,1,0,0],[1,0,1,0]);self.assertEqual(r['dice'],.5);self.assertAlmostEqual(r['iou'],1/3);self.assertEqual(r['reference_ml'],.004);self.assertEqual(overlap([0],[0])['dice'],1)
 def test_threshold_does_not_use_test_labels(self):
  rows=generate(4);a=evaluate(rows);b=copy.deepcopy(rows)
  for r in b:
   if r['split']=='test':r['data']['mask']=[1-v for v in r['data']['mask']]
  self.assertEqual(a['threshold'],evaluate(b)['threshold'])


class SpacingIntegrityTests(unittest.TestCase):
 def test_independent_units_and_anisotropic_voxels(self):
  self.assertEqual(voxel_volume_ml([2,3,4]),.024)
  r=overlap([1,1,0],[1,0,0],voxel_volume_ml([2,3,4]));self.assertEqual(r['reference_ml'],.048);self.assertEqual(r['predicted_ml'],.024);self.assertEqual(r['absolute_volume_error_ml'],.024)
 def test_invalid_spacing_and_explicit_volume_fail(self):
  for spacing in [None,[],[1,2],[1,2,3,4],[True,1,2],[0,1,2],[-1,1,2],['1',1,2],[float('nan'),1,2],[float('inf'),1,2],[1e308,1e308,1e308],[1e-300,1e-300,1e-300]]:
   with self.assertRaises(ValueError):voxel_volume_ml(spacing)
  for volume in [True,False,'0.002',0,-1,float('inf'),float('nan')]:
   with self.assertRaises(ValueError):overlap([1],[1],volume)
  with self.assertRaises(ValueError):overlap([1,1],[1,1],1e308)
 def test_report_spacing_drives_all_physical_volumes(self):
  from unittest.mock import patch
  import src.method as method
  rows=generate(4);before=evaluate(rows)
  with patch.object(method,'SPACING',(2.,3.,4.)):
   after=evaluate(rows);self.assertEqual(after['voxel_volume_ml'],.024);self.assertEqual(after['spacing_mm'],[2.,3.,4.]);self.assertEqual(before['threshold'],after['threshold'])
   for a,b in zip(before['test_cases'],after['test_cases']):
    self.assertEqual(a['dice'],b['dice']);self.assertEqual(a['iou'],b['iou'])
    for key in ['reference_ml','predicted_ml','absolute_volume_error_ml']:self.assertAlmostEqual(b[key],a[key]*12)
 def test_default_matches_original_fixed_voxel_oracle(self):
  self.assertEqual(voxel_volume_ml(SPACING),.002);self.assertEqual(overlap([1,0],[1,1]),overlap([1,0],[1,1],.002))
