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
