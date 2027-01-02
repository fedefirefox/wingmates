"""Build the WingMates CC BY-NC 4.0 file index, or check a downloaded one."""
import argparse
from pathlib import Path
import duckdb

root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('destination', type=Path)
parser.add_argument('--check', action='store_true')
args = parser.parse_args()
db = duckdb.connect()
table = db.read_csv(str(root/'docs/catalogue/assets.csv'), header=True, all_varchar=True)
table.create_view('source_rows')
db.execute("""
    CREATE VIEW catalogue AS SELECT * REPLACE (
      level::INTEGER AS level, triangles::BIGINT AS triangles, bytes::BIGINT AS bytes,
      width_px::INTEGER AS width_px, height_px::INTEGER AS height_px,
      rigged::BOOLEAN AS rigged, fps::DOUBLE AS fps
    ) FROM source_rows
""")
if not args.check:
    db.table('catalogue').write_parquet(str(args.destination), compression='zstd')
db.read_parquet(str(args.destination)).create_view('published')
for a, b in [('catalogue', 'published'), ('published', 'catalogue')]:
    if db.execute(f'SELECT * FROM {a} EXCEPT ALL SELECT * FROM {b}').fetchone():
        raise SystemExit('Parquet and CSV disagree')
print(db.execute("SELECT kind, count(*) FROM published GROUP BY kind ORDER BY kind").fetchall())
print(db.execute("SELECT count(*) FROM published WHERE motion IS NOT NULL").fetchone()[0], 'motion results')
