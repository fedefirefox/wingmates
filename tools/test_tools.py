"""Offline regression checks with generated numbers and disposable local files. No game data."""
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch
import hashlib
import io
import json
import os
import runpy
import shutil
import subprocess
import struct
import sys
import unittest
import wave

import numpy as np

ROOT = Path(__file__).resolve().parents[1] / 'plugins/wingmates/skills'


def tool(skill, filename):
    return SimpleNamespace(**runpy.run_path(str(ROOT/skill/'scripts'/(filename+'.py'))))


class Tools(unittest.TestCase):
    def test_lod_change_localizes_a_persistent_colour_step(self):
        scan = tool('performance', 'lod_steps').scan
        clip = np.full((26, 90, 160, 3), 50, dtype=np.uint8)
        clip[12:, 10:13, 100:102] = [120, 15, 45]
        result = scan(iter(clip), 24)
        self.assertEqual((result['flagged'],result['tested']), (1,9))
        event, = result['peaks']
        self.assertEqual((event['frame'],event['seconds'],event['cells']), (12,.5,6))
        self.assertAlmostEqual(event['x'],100.5/160)
        self.assertAlmostEqual(event['y'],10.5/90)
        self.assertGreater(result['score_per_second'],0)

    def test_lod_excludes_flash_fade_and_global_light(self):
        scan = tool('performance', 'lod_steps').scan
        clip = np.full((24, 90, 160, 3), 40, dtype=np.uint8)
        clip[11:, :, :] += 55
        clip[12, 10:20, 10:20] += 125
        clip[:, 20:30, 30:60] += (np.arange(24,dtype=np.uint8)*5)[:,None,None,None]
        self.assertEqual(scan(clip, 60)['flagged'],0)
        for frames, rate in [(clip[:17],60),(clip,0),(clip,float('nan')),(clip[:,:,:80],30)]:
            with self.assertRaises(ValueError):
                scan(frames,rate)

    def test_camera_step_and_wrapped_turn(self):
        measure = tool('flight','camera_steps').measure
        rows = [dict(time_s=t, x_cm=t*100, y_cm=0, z_cm=0, yaw_deg=yaw)
                for t,yaw in [(0,178),(.1,179),(.3,-179),(.4,-178),(.5,-177)]]
        smooth = measure(rows)
        for k in ('acceleration_cm_s2','yaw_acceleration_deg_s2'):
            self.assertLess(smooth[k][0]['value'], 1e-8)
        rows[-1].update(x_cm=40,yaw_deg=-166)
        jump = measure(rows,1)
        self.assertAlmostEqual(jump['acceleration_cm_s2'][0]['value'],1000)
        self.assertEqual(jump['yaw_acceleration_deg_s2'][0]['seconds'],.4)
        for bad in [rows[:2], rows+[rows[-1]], [{}], [dict(rows[0],x_cm='nan')]]:
            with self.assertRaises(ValueError):
                measure(bad)

    def test_upload_approval(self):
        with patch.object(sys, 'path', [str(ROOT/'release/scripts'), *sys.path]):
            stage = tool('release', 'verify_stage')
        with TemporaryDirectory() as directory:
            folder = Path(directory)/'Upload'
            folder.mkdir()
            manifest = folder.parent/'approval.json'
            sample = {'game.bin': b'1234', '.launcher': b'run'}
            for name, data in sample.items():
                (folder/name).write_bytes(data)
            entries = {k: {'bytes': len(v), 'sha256': hashlib.sha256(v).hexdigest()}
                       for k, v in sample.items()}
            manifest.write_bytes(json.dumps(entries).encode())
            pin = hashlib.sha256(manifest.read_bytes()).hexdigest()
            self.assertEqual(stage.verify(folder, manifest, pin), (2, 7))
            with self.assertRaisesRegex(ValueError, 'approved'):
                stage.verify(folder, manifest, '0'*64)
            extra = folder/'play.sav'
            extra.write_bytes(b'personal')
            with self.assertRaisesRegex(ValueError, 'Unexpected files'):
                stage.verify(folder, manifest, pin)
            extra.unlink()
            (folder/'game.bin').write_bytes(b'4321')
            with self.assertRaisesRegex(ValueError, 'SHA-256 mismatch'):
                stage.verify(folder, manifest, pin)
            (folder/'game.bin').unlink()
            with self.assertRaisesRegex(ValueError, 'Missing files'):
                stage.verify(folder, manifest, pin)

    def test_bad_upload_inventory(self):
        with patch.object(sys, 'path', [str(ROOT/'release/scripts'), *sys.path]):
            stage = tool('release', 'verify_stage')
        entry = {'bytes': 1, 'sha256': 'f'*64}
        for name in ['Game/Saved/Slot1', 'a.sav', 'Logs/player.txt', '../outside',
                     '/root', 'dir//item', 'name:stream', 'bad./file', 'GAME.BIN']:
            with self.subTest(name=name), self.assertRaises(ValueError):
                raw = json.dumps({'game.bin': entry, name: entry}).encode()
                stage.inventory(raw, hashlib.sha256(raw).hexdigest())
        with self.assertRaisesRegex(ValueError, 'Duplicate'):
            raw = b'{"item": {}, "item": {}}'
            stage.inventory(raw, hashlib.sha256(raw).hexdigest())

    @unittest.skipUnless(os.environ.get('WINGMATES_FFMPEG') or shutil.which('ffmpeg'), 'Optional FFmpeg executable missing')
    def test_ffmpeg_connector(self):
        ffmpeg = os.environ.get('WINGMATES_FFMPEG') or shutil.which('ffmpeg')
        toolset = tool('playtest','frame_flash')
        take = np.full((5,180,320),40,dtype=np.uint8)
        take[2,16:24,8:16] = 140
        with TemporaryDirectory() as directory:
            clip = Path(directory)/'brightness test.mkv'
            subprocess.run([ffmpeg,'-nostdin','-v','error','-n','-f','rawvideo','-s','320x180',
                            '-pix_fmt','gray','-r','24','-i','pipe:0','-an','-threads','1',
                            '-c:v','ffv1',str(clip)],input=take.tobytes(),check=True,timeout=30)
            frames = toolset.decode(clip,ffmpeg)
            self.assertEqual(list(toolset.flashes(frames,35)),[(2,8,16,100.0)])
            lod = tool('performance','lod_steps')
            approach = np.full((24,180,320,3),40,dtype=np.uint8)
            approach[11:,60:80,80:100] = (130,70,100)
            movie = Path(directory)/'level switch.mkv'
            subprocess.run([ffmpeg,'-nostdin','-v','error','-n','-f','rawvideo','-s','320x180',
                            '-pix_fmt','rgb24','-r','24','-i','pipe:0','-an','-threads','1',
                            '-c:v','ffv1',str(movie)],input=approach.tobytes(),check=True,timeout=30)
            hit, = lod.scan(lod.decode(movie,ffmpeg),24)['peaks']
            self.assertEqual(hit['frame'],11)

    def test_capsule_fit(self):
        fit = tool('blender-export', 'capsule_fit').fit
        p = np.array([[0,2,0],[1,2,0],[2,0,1],[1,0,0]], dtype=float)
        g = [[[0,0,0,1],[2,0,0,2]]]
        result = fit(p,[1,.5,0,1],g,.5)
        np.testing.assert_allclose(result, [[0,1.5,0],[1,1.75,0],p[2],p[3]])
        self.assertEqual(p[0,1],2)
        with self.assertRaises(ValueError):
            fit(p,[1,1,1,1],[[[0,0,0,1]]*2],.5)

    def test_detail_transfer(self):
        follow = tool('retarget','follow_skin').follow
        x = np.array([[1,0,0],[2,0,0]])
        layer = [[1,0,0],[2,0,0],[4,0,0],[1.25,0,0]]
        expected = [[1,0,1],[2,0,0],[4,0,0],[1.25,0,.5]]
        for n in (1,16):
            np.testing.assert_allclose(follow(x,x+[0,0,1],layer,[1,0,1,1],.5,n),expected)
        with self.assertRaises(ValueError):
            follow(x,x[:1],layer,[1,0,1,1],.5)

    def test_scale_rows(self):
        rows = tool('blender-export','scale_rows').rows
        ring = np.array(list(rows([(0,1),(1,1),(2,.5)],8,1)))
        np.testing.assert_allclose(ring[:8,2],0)
        self.assertAlmostEqual(ring[8,2],np.pi/4)
        self.assertAlmostEqual(ring[8,5],np.pi/8)
        self.assertLess(ring[-1,6],ring[0,6])
        self.assertTrue(np.all(np.diff(ring[::8,2])>0))
        with self.assertRaises(ValueError):
            list(rows([(0,1),(0,2)],8,1))

    def test_chain_length(self):
        resize = tool('flight','resize_chain').resize
        poses = np.array([[[1,1,0],[2,1,0],[2,2,0]],[[1,1,0],[1,2,0],[0,2,0]]])
        variant = resize(poses,[-1,0,1],[1,2,1])
        np.testing.assert_allclose(variant[:,2],[[3,2,0],[0,3,0]])
        np.testing.assert_allclose(variant[:,2]-variant[:,1],poses[:,2]-poses[:,1])
        with self.assertRaises(ValueError):
            resize(poses,[-1,2,1],[1,2,1])

    def test_layer_gap(self):
        report = tool('clothing','layer_gap').report
        for clearance, n in [(-.01,1),(.02,0)]:
            result = report([[0,0,0]],[[0,0,3]],[[0,0,clearance],[0,0,5]],.1,.015)
            self.assertEqual((result['outside'],result['too_close']),(1,n))
            self.assertAlmostEqual(result['minimum'],clearance)
        with self.assertRaises(ValueError):
            report([[0,0,0]],[[0,0,0]],[[0,0,0]],1,.1)

    def test_opening(self):
        report = tool('cities','clearance').report
        route = [dict(station='gate',left=-2,right=2,ceiling=3,x=.8,width=2,height=2),
                 dict(station='hall',left=-2,right=2,ceiling=1.9,x=0,width=2,height=2)]
        result = report(route,.1)
        self.assertEqual(result['below_margin'],1)
        self.assertEqual(result['worst']['side'],'top')
        route[1]['ceiling']=3
        self.assertEqual(report(route,.1)['below_margin'],0)
        self.assertEqual(report(route,.25)['worst']['side'],'right')

    def test_recovery(self):
        measure = tool('combat','strike_trace').measure
        seq = [dict(seconds=i*.02,planted=int(i!=2),impact=int(i==1),foot_x=x,foot_y=0,foot_z=0,
                    tip_x=y,tip_y=0,tip_z=0) for i,(x,y) in enumerate([(0,0),(.2,3),(1,4),(2,4)])]
        stats = measure(seq,.03)
        self.assertEqual((stats['plants'],stats['max_foot_drift'],stats['speed_at']),(2,.2,.02))
        seq[1]['foot_x']=0
        self.assertEqual(measure(seq,.03)['max_foot_drift'],0)
        with self.assertRaises(ValueError):
            measure(seq,.01)

    def test_shared_flash(self):
        scan = tool('playtest','frame_flash').flashes
        take = np.full((3,180,320),40,dtype=np.uint8)
        for level in (140,0):
            take[1,8:16,24:32] = level
            self.assertEqual(list(scan(take,30)),[(1,24,8,abs(40-level))])
        take[2]=take[1]
        self.assertEqual(list(scan(take,30)),[])
        with self.assertRaises(ValueError):
            list(scan(take[:2],30))

    def test_strand_shape(self):
        shape = tool('faces-hair', 'strand_shape').measure
        p = np.zeros((1026, 4, 3))
        p[:, :, 0] = np.arange(4)
        self.assertEqual(shape(p, .4)['flagged'], 0)
        p[0, 0] = p[0, 1]
        p[1025, 2, 1] = 1.
        stats = shape(p, .4)
        self.assertEqual((stats['flagged'], stats['worst_strand'], stats['skipped_strands']),
                         (1, 1025, 1))
        self.assertAlmostEqual(stats['peak'], shape(p*3+4, .4)['peak'])
        for bad in (p[:1], p[:, :3], p*np.nan):
            with self.assertRaises(ValueError):
                shape(bad, .4)

    def test_cloth_strain(self):
        check = tool('clothing', 'cloth_strain').measure
        rest = np.array([[0,0,0], [1,0,0], [0,1,0], [0,-1,0]])
        triangles = [[0,1,2], [0,3,1]]
        rigid = check(rest, rest[:, [1,2,0]]+2, triangles)
        self.assertEqual((rigid['edges'], rigid['stretch_p95'], rigid['changed_folds']), (5,1,0))
        bend = rest.copy()
        bend[3] = [0,0,-1]
        report = check(rest, bend, triangles)
        self.assertEqual((report['changed_folds'], report['worst_fold_edge']), (1, [0,1]))
        self.assertAlmostEqual(report['max_fold_change'], 90.)
        self.assertEqual(check(rest, rest*2, triangles)['max_ratio'], 2.)
        self.assertIsNone(check(rest, rest, triangles[:1])['max_fold_change'])
        for faces in ([[0,1,-1]], [[0,1,4]], [[0,1,1]], triangles+[[2,1,0]]):
            with self.assertRaises(ValueError):
                check(rest, rest, faces)

    def test_wing_motion(self):
        wing = tool('flight', 'wing_motion')
        rows = [(i*.25, -2,0,z, 2,0,z) for i,z in enumerate((-1,0,1,.45,.6,-1,0,1))]
        report = wing.measure(rows, -.5, .5, .25)
        self.assertEqual(report['span_max'], 4)
        self.assertEqual(report['mean_tip_range'], 2)
        self.assertEqual(report['crossings_s'], [.375, 1.625])
        self.assertAlmostEqual(report['median_period_s'], 1.25)
        self.assertIsNone(wing.measure(rows[:4], -.5, .5, .25)['median_period_s'])
        for bad in (rows+rows, rows[::2], [], [rows[0], (1,0,0,0,0,0,np.nan)]):
            with self.assertRaises(ValueError):
                wing.measure(bad, -.5, .5, .25)
        with TemporaryDirectory() as d:
            csv = Path(d)/'take.csv'
            csv.write_text(','.join(wing.FIELDS)+'\n'+'\n'.join(','.join(map(str,r)) for r in rows))
            self.assertEqual(wing.measure(wing.read(csv), -.5, .5, .25), report)
            csv.write_text('seconds,lx\n1,2\n')
            with self.assertRaises(ValueError):
                list(wing.read(csv))

    def test_mesh_diff(self):
        match = tool('unreal-import', 'check_mesh').check
        base = dict(cm=[10,20,15], uv=1, slots=['wood'], used=[0], tris=32)
        src = dict(levels=[base, dict(base, tris=14)])
        target = dict(cm=[15,20,10], tris=[32,14], slots=['wood'], assigned=[True], hulls=1, screens=[1,.6])
        self.assertEqual(match(src, target, 1), [])
        for field, wrong in [('hulls',0),('tris',[32]),('tris',[31,14]),('cm',[10,20,25]),
                             ('slots',['rock']),('assigned',[False]),('screens',[1,0]),('screens',[1,2])]:
            self.assertTrue(match(src, dict(target, **{field:wrong}), 1), field)
        for change in (dict(uv=0),dict(used=[]),dict(tris=33)):
            self.assertTrue(match(dict(levels=[base,dict(base,**change)]), target, 1))

    def test_mesh_editor_adapter_with_stub(self):
        ns = SimpleNamespace
        class Prop:
            def get_editor_property(self, key):
                return dict(static_materials=[ns(get_editor_property=lambda _: 'wood')])[key]
            def get_num_triangles(self, level): return [80,30][level]
            def get_material(self, index): return 'Wood'
            def get_bounding_box(self): return ns(min=ns(x=-1,y=2,z=3),max=ns(x=1,y=5,z=7))
        api = ns(get_lod_count=lambda m: 2, get_lod_screen_sizes=lambda m: [1,.5,0],
                 get_convex_collision_count=lambda m: 1)
        ue = ns(StaticMesh=Prop, StaticMeshEditorSubsystem=object, get_editor_subsystem=lambda t: api,
                load_asset=lambda p: Prop())
        with patch.dict(sys.modules, unreal=ue):
            measured = tool('unreal-import', 'check_mesh').capture('sample')
        self.assertEqual(measured, dict(cm=[2,3,4],tris=[80,30],slots=['wood'],assigned=[True],
                                       hulls=1,screens=[1,.5]))

    def test_materials(self):
        audit = tool('materials', 'material_children')
        rows = [dict(asset='a',chain=['mid','base'],flags=['switch']),
                dict(asset='b',chain=['other'],flags=[]),dict(asset='c',chain=[],flags=[],unknown=['parent'])]
        self.assertEqual([r['asset'] for r in audit.affected(rows,['base'])],['a','c'])
        with self.assertRaises(ValueError): list(audit.affected(rows,[]))

    def test_color(self):
        photo = tool('faces-hair','portrait_metrics')
        def rgb(color):
            return SimpleNamespace(mode='RGB',width=3,height=3,load=lambda:{(x,y):color for x in range(3) for y in range(3)})
        gray = rgb((128,128,128))
        result = photo.compare(gray, gray, [('skin',1,1,1,1)], 1)['skin']
        self.assertAlmostEqual(result['reference']['Y'],.2158605)
        self.assertEqual(result['delta']['rg'], 0)
        self.assertIsNone(photo.spot(rgb((255,0,0)),1,1,1)['rg'])
        with self.assertRaises(ValueError): photo.spot(gray,0,0,1)

    def test_timing(self):
        f = tool('retarget','fbx_timing')
        data = (b'Kaydara FBX Binary' + f.RATE + struct.pack('<d',30) +
                b'LocalStart'+f.TIME+struct.pack('<q',100)+b'LocalStop'+f.TIME+struct.pack('<q',f.TICKS+100))
        self.assertEqual(f.measure(data),dict(seconds=1.0,intervals=30,fps=30))
        with self.assertRaises(ValueError): f.measure(data[:-2])

    def test_pose(self):
        compare = tool('retarget','compare_rig').compare
        a = {'rest':{'Foot':[2,4,1]}}
        b = {'rest':{'foot':[2,-4,1]}}
        self.assertEqual(compare(a,b,'y')['worst']['error_cm'],0)
        self.assertEqual(compare(a,b)['worst']['error_cm'],8)
        with self.assertRaises(ValueError): compare(a,{'rest':{'arm':[0,0,0]}})

    def test_profile(self):
        measure = tool('performance','profile_summary').summarize
        stats = measure(io.StringIO('gpu,frame\n99,1\n1,2\n,3\n3,4\n'),1,3,['gpu'])
        self.assertEqual(stats['gpu'],dict(samples=2,missing=1,median=2,p95=3))
        with self.assertRaises(ValueError): measure(io.StringIO('gpu\n2\n'),0,2,['gpu'])

    def test_paired_frames(self):
        compare = tool('performance','paired_frames').compare
        head = 'view,scale_pct,frame_ms\n'
        a = 'ridge,80,10\nbank,80,30\ntower,100,80\nout,100,30\n'
        b = 'bank,80,20\nin,100,10\ntower,70,5\nridge,80,12\n'
        result = compare(io.StringIO(head+a), io.StringIO(head+b))
        self.assertEqual((result['pairs'],result['changed_scale']), (2,1))
        self.assertEqual((result['only_before'],result['only_after']), (1,1))
        self.assertEqual(result['before']['fps'], 50)
        self.assertEqual(result['after']['p95_ms'], 20)
        self.assertEqual(result['before']['p99_ms'], 30)
        self.assertEqual(result['gain_fps'], 12.5)

    def test_paired_frames_rejects_bad_controls(self):
        compare = tool('performance','paired_frames').compare
        head = 'view,scale_pct,frame_ms\n'
        valid = 'bridge,80,20\n'
        for bad in ('bridge,60,5\n', 'lake,80,18\n', valid*2, 'bridge,80,nan\n',
                    'bridge,80,0\n', 'bridge,inf,20\n', 'bridge,80\n', ',80,20\n'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                compare(io.StringIO(head+valid), io.StringIO(head+bad))

    def test_wave(self):
        probe = tool('voice','wav_check')
        self.assertTrue(probe.measure(np.linspace(0,.8,100).reshape(-1,1),48000)['review_loop'])
        with TemporaryDirectory() as d:
            file = Path(d)/'silence.wav'
            with wave.open(str(file),'wb') as w:
                w.setparams((2,2,48000,0,'NONE',''))
                w.writeframes(b'\0'*400)
            self.assertEqual(probe.read(file)['hot_samples'],0)
            self.assertFalse(probe.read(file)['review_loop'])

    def test_gameplay(self):
        audit = tool('playtest','check_run').audit
        run = dict(mode='walk',exit=0)
        def check(text, log=(), process=run):
            return audit(process,text,log,'walk',['spawn','step'],'PASS')
        report = 'spawn\nstep\nPASS'
        self.assertFalse(check(report))
        self.assertTrue(check('step\nspawn\nPASS'))
        self.assertTrue(check(report+'\nERROR'))
        self.assertTrue(check(report,['Fatal error!']))
        self.assertTrue(check(report,process=dict(run,exit=1)))
        self.assertTrue(check(report,process=dict(run,mode='fly')))

    def test_packages(self):
        scan = tool('release','check_size').scan
        verify = tool('release','verify_copy').verify
        with TemporaryDirectory() as d:
            a,b = Path(d)/'a',Path(d)/'b'
            for folder in [a,b]:
                folder.mkdir()
                (folder/'demo').write_bytes(b'abcd')
            self.assertEqual(scan(a,4,['demo'])['exit_code'],0)
            self.assertEqual(scan(a,3)['exit_code'],1)
            self.assertEqual(scan(a,4,['absent'])['exit_code'],2)
            self.assertEqual(verify(a,b),1)
            (b/'demo').write_bytes(b'efgh')
            with self.assertRaises(ValueError): verify(a,b)
            with self.assertRaises(ValueError): verify(a,a)
            (b/'extra').touch()
            with self.assertRaises(ValueError): verify(a,b)

    def test_linked_copy(self):
        with TemporaryDirectory() as d:
            a,b = Path(d)/'a',Path(d)/'b'
            a.mkdir()
            b.mkdir()
            (a/'file').write_bytes(b'ab')
            try:
                os.link(a/'file',b/'file')
            except OSError:
                self.skipTest('Hard links unavailable')
            with self.assertRaises(ValueError): tool('release','verify_copy').verify(a,b)


if __name__ == '__main__':
    unittest.main()
