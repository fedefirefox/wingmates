"""Exercise the shipped helper as two users in disposable workspaces."""
import concurrent.futures, json, os, subprocess, sys, tempfile, unittest
from pathlib import Path

WM = Path(__file__).resolve().parents[1]/'plugins/wingmates/skills/guide/scripts/wm.py'
class TestBoard(unittest.TestCase):
    def setUp(self):
        temp=tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root=Path(temp.name)
        self.home=self.root/'.wingmates'
        self.call('init')
        self.call('want','Claude','F1','A1','P0','<portrait>','one head')
        self.call('want','Codex','F2','A2','P1','video','matched')
        (self.root/'proof').write_text("measured")
    def call(self,*args,fail=False,anycode=False):
        res=subprocess.run([sys.executable,str(WM if args[0]=='init' else self.home/'wm.py'),*args],cwd=self.root,
                           capture_output=True,encoding="utf8",env=dict(os.environ,PYTHONUTF8='1'))
        if not anycode:self.assertEqual(res.returncode!=0,fail,res.stderr or res.stdout)
        return res
    def test_collision(self):
        self.call('init',fail=True)
        self.call('claim','Claude','F1','mesh')
        self.call('claim','Codex','F2','MESH/head',fail=True)
        self.call('release','Codex','F1','oops',fail=True)
        self.call('claim','Codex','F2','../outside',fail=True)
        self.call('claim','Codex','F2','film')
        self.call('post','Codex','F1','reply','Re 1. legacy mesh')
        self.assertIn('Re 1',self.call('read','--since','4').stdout)
        html=(self.home/'index.html').read_text(encoding='utf8')
        self.assertIn('&lt;portrait&gt;',html)
        self.assertNotIn('<portrait>',html)
    def test_simultaneous_build(self):
        with concurrent.futures.ThreadPoolExecutor(2) as pool:
            results=list(pool.map(lambda a:self.call('claim',*a,'@build',anycode=True),[('Claude','F1'),('Codex','F2')]))
        self.assertEqual(sorted(r.returncode for r in results),[0,1])
        self.assertIn('Conflict',next(r.stderr for r in results if r.returncode))
    def test_stages(self):
        ship=['ship','Lead','A1','proof','approved','--approved']
        self.call(*ship,fail=True)
        self.call('claim','Claude','F1','src')
        self.call('stage','Claude','F1','tested','proof','skipped',fail=True)
        self.call('stage','Claude','F1','written','missing','bad',fail=True)
        for stage in ['written','built','tested']:
            self.call('stage','Claude','F1',stage,'proof','checked')
        self.call('reopen','Claude','F1','built','proof','recheck')
        self.call('stage','Claude','F1','tested','proof','verified')
        self.call(*ship,fail=True)
        self.call('release','Claude','F1','ready')
        self.call(*ship[:-1],fail=True)
        (self.root/'proof').write_text('changed')
        self.call(*ship,fail=True)
        (self.root/'proof').write_text('measured')
        self.call(*ship)
        self.call('refresh')
        self.call('want','Codex','F3','A1','P0','late','check',fail=True)
        self.assertEqual(json.loads((self.home/'build-A1.json').read_text())['tasks'][0]['stage'],4)
    def test_defer(self):
        self.call('claim','Claude','F1','src')
        self.call('defer','Claude','F1','A2','later',fail=True)
        self.call('defer','Claude','F1','A2','later','--approved')
        self.assertIn('F1 | A2',(self.home/'TASKS.md').read_text(encoding='utf8'))
if __name__=='__main__': unittest.main()
