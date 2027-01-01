import contextlib, io, tempfile, unittest
from case import root, audit

class AuditTests(unittest.TestCase):
    def test_demo(self):
        out=io.StringIO()
        with contextlib.redirect_stdout(out):
            audit(root/'demo.csv')
        self.assertIn('total 44.8745 39.5596 5.3149',out.getvalue())
        self.assertIn('ingredients 33.1062 32.339 0.7672',out.getvalue())

    def test_bad_data(self):
        data=(root/'demo.csv').read_text().splitlines()
        with tempfile.TemporaryDirectory() as folder:
            p=type(root)(folder)/'check.csv'
            for row in (data[2],data[1].replace(',531,',',0,'),data[1].replace('choice','other')):
                p.write_text('\n'.join([data[0],row]+data[2:]))
                with self.assertRaises(ValueError):
                    audit(p)
