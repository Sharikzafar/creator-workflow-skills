import unittest,tempfile,pathlib,hashlib,copy
from preflight import check
class Test(unittest.TestCase):
    def setUp(self):
        self.t=tempfile.TemporaryDirectory();self.root=pathlib.Path(self.t.name)
        (self.root/"synthetic.txt").write_text("TEST FIXTURE ONLY")
        e={"path":"synthetic.txt","sha256":hashlib.sha256((self.root/"synthetic.txt").read_bytes()).hexdigest()}
        g={n:{"status":"owner_approved","reviewRef":"TEST ONLY","evidence":e.copy()} for n in ("story","character","voice","motion","production","publish")}
        for n in ("authenticity","finalQa"):g[n]={"status":"review_passed","reviewRef":"TEST ONLY","evidence":e.copy()}
        self.d={"schemaVersion":1,"project":"TEST","episode":"TEST","mediaMode":"local-no-metered","requireAuthenticity":True,"gates":g,"characters":[{"id":"A","version":"v1"}],"assets":[{"id":"rig","origin":"test","license":"test","evidence":e.copy()}],"shots":[{"id":"S1","in_sec":0,"out_sec":1,"timingStatus":"measured","characters":{"A":"v1"},"purpose":"test","bodyAction":"test","faceEyeLine":"test","propContact":"none","camera":"test","sound":"room","line":"test","speaker":"A","listenerReaction":"none in solo shot"}],"master":e.copy()}
    def tearDown(self):self.t.cleanup()
    def test_valid_synthetic(self):self.assertEqual(check(self.d,self.root,"publish"),[])
    def test_pending_story(self):self.d["gates"]["story"]["status"]="pending";self.assertTrue(check(self.d,self.root,"art"))
    def test_metered(self):self.d["mediaMode"]="metered";self.assertTrue(check(self.d,self.root,"final"))
    def test_unmeasured(self):self.d["shots"][0]["timingStatus"]="draft";self.assertTrue(check(self.d,self.root,"motion"))
    def test_identity_drift(self):self.d["shots"][0]["characters"]["A"]="v2";self.assertTrue(check(self.d,self.root,"final"))
    def test_tamper(self):(self.root/"synthetic.txt").write_text("changed");self.assertTrue(check(self.d,self.root,"publish"))
    def test_escaped_path(self):self.d["gates"]["voice"]["evidence"]["path"]="../secret";self.assertTrue(check(self.d,self.root,"motion"))
    def test_listener_missing(self):del self.d["shots"][0]["listenerReaction"];self.assertTrue(check(self.d,self.root,"final"))
    def test_reviewer_not_owner(self):self.d["gates"]["production"]["status"]="review_passed";self.assertTrue(check(self.d,self.root,"final"))
    def test_missing_authenticity(self):self.d["gates"]["authenticity"]={};self.assertTrue(check(self.d,self.root,"art"))
    def test_duplicate_character_ids(self): self.d["characters"].append({"id":"A","version":"v1"});self.assertTrue(check(self.d,self.root,"motion"))
    def test_missing_master(self): self.d["master"]={};self.assertTrue(check(self.d,self.root,"publish"))
    def test_shot_overlap(self):
        self.d["shots"].append({**self.d["shots"][0],"id":"S2","in_sec":0.5,"out_sec":1.5});self.assertTrue(check(self.d,self.root,"motion"))
if __name__=="__main__":unittest.main()
