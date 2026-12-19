import unittest
from home_dashboard import records,render
class Tests(unittest.TestCase):
 def test_missing(self):self.assertEqual(records([{"entity_id":"light.demo","state":"unavailable"}])[0]["state"],"Unavailable")
 def test_unknown(self):self.assertEqual(records([{"entity_id":"light.demo"}])[0]["state"],"Unavailable")
 def test_filter(self):self.assertEqual(records([{"entity_id":"person.demo","state":"home"}]),[])
 def test_escape(self):
  self.assertNotIn("<script>",render([{"entity_id":"light.demo","state":"on","attributes":{"friendly_name":"<script>"}}]))
 def test_unit(self):self.assertEqual(records([{"entity_id":"sensor.temp","state":"22","attributes":{"unit_of_measurement":"°C"}}])[0]["unit"],"°C")
 def test_no_private_attrs(self):self.assertNotIn("SECRET_SAMPLE",render([{"entity_id":"light.demo","state":"on","attributes":{"unused":"SECRET_SAMPLE"}}]))
