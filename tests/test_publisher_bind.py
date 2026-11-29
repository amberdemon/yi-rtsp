"""Separate private-network listening from local bridge control/ingest."""
from pathlib import Path
import sys,tempfile,unittest
APP=Path(__file__).resolve().parents[1]/'yi_home/rootfs/opt/yi-home/app'
sys.path.insert(0,str(APP))
from yi_media_publisher import Go2RTCPublisherConfig,YiGo2RTCPublisher

class PublisherBindTest(unittest.TestCase):
    def test_network_listener_keeps_control_and_ingest_on_loopback(self):
        with tempfile.TemporaryDirectory() as d:
            publisher=YiGo2RTCPublisher(Go2RTCPublisherConfig(binary=Path('/bin/true'),state_dir=Path(d),api_bind='0.0.0.0'))
            self.assertIn('listen: "0.0.0.0:1984"',publisher._render_config([]))
            self.assertEqual(publisher.api_base,'http://127.0.0.1:1984')
            self.assertEqual(publisher.ingest_host,'127.0.0.1')
    def test_default_listener_remains_loopback(self):
        with tempfile.TemporaryDirectory() as d:
            publisher=YiGo2RTCPublisher(Go2RTCPublisherConfig(binary=Path('/bin/true'),state_dir=Path(d)))
            self.assertIn('listen: "127.0.0.1:1984"',publisher._render_config([]))

if __name__=='__main__':unittest.main()
