import sqlite3,tempfile,unittest
from pathlib import Path
from pui89_home.storage_health import inspect_local_storage
NOW="2026-12-31T12:00:00+07:00"


class StorageHealthTests(unittest.TestCase):
 def database(self,folder):
  p=Path(folder)/"events.db"
  db=sqlite3.connect(p)
  db.execute("CREATE TABLE events(id INTEGER PRIMARY KEY,payload TEXT)")
  db.execute("PRAGMA user_version=4")
  db.commit()
  db.close()
  return p

 def test_healthy_read_only_inspection(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.database(d)
   r=inspect_local_storage(p,minimum_free_bytes=0,expected_schema_version=4,observed_at=NOW)
   self.assertEqual(r["state"],"HEALTHY_READ_ONLY")
   self.assertEqual(r["sqlite_integrity"],"ok")
   self.assertGreaterEqual(r["database_footprint_bytes"],r["database_bytes"])
   self.assertFalse(r["storage_write_authority"])
   self.assertFalse(r["data_deletion_authority"])

 def test_missing_database_holds(self):
  with tempfile.TemporaryDirectory() as d:
   r=inspect_local_storage(Path(d)/"missing.db",minimum_free_bytes=0,observed_at=NOW)
   self.assertEqual(r["state"],"HOLD")
   self.assertIn("database_missing_or_not_a_regular_file",r["reasons"])

 def test_configured_free_space_threshold_holds(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.database(d)
   # A fixed impossible threshold avoids races with shared CI runner disk cleanup.
   r=inspect_local_storage(p,minimum_free_bytes=10**30,observed_at=NOW)
   self.assertEqual(r["state"],"HOLD")
   self.assertIn("free_space_below_configured_minimum",r["reasons"])

 def test_database_size_limit_holds(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.database(d)
   r=inspect_local_storage(p,minimum_free_bytes=0,maximum_database_bytes=1,observed_at=NOW)
   self.assertEqual(r["state"],"HOLD")
   self.assertIn("database_size_limit_exceeded_including_sidecars",r["reasons"])

 def test_schema_mismatch_holds(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.database(d)
   r=inspect_local_storage(p,minimum_free_bytes=0,expected_schema_version=5,observed_at=NOW)
   self.assertEqual(r["state"],"HOLD")
   self.assertIn("sqlite_schema_version_mismatch",r["reasons"])

 def test_invalid_threshold_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.database(d)
   r=inspect_local_storage(p,minimum_free_bytes=True,observed_at=NOW)
   self.assertEqual(r["state"],"HOLD")

 def test_naive_timestamp_rejected(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.database(d)
   r=inspect_local_storage(p,minimum_free_bytes=0,observed_at="2026-12-31T12:00:00")
   self.assertEqual(r["state"],"HOLD")

 def test_invalid_database_path_fails_closed(self):
  for value in (None, True, 42):
   with self.subTest(value=value):
    r=inspect_local_storage(value,minimum_free_bytes=0,observed_at=NOW)
    self.assertEqual(r["state"],"HOLD")
    self.assertIn("database_path_invalid",r["reasons"])

 def test_directory_is_not_accepted_as_database(self):
  with tempfile.TemporaryDirectory() as d:
   r=inspect_local_storage(d,minimum_free_bytes=0,observed_at=NOW)
   self.assertEqual(r["state"],"HOLD")
   self.assertIn("database_missing_or_not_a_regular_file",r["reasons"])

 def test_wal_and_shm_are_included_in_database_capacity(self):
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"events.db"
   writer=sqlite3.connect(p)
   writer.execute("PRAGMA journal_mode=WAL")
   writer.execute("CREATE TABLE events(id INTEGER PRIMARY KEY,payload TEXT)")
   writer.executemany("INSERT INTO events(payload) VALUES (?)",[(str(i)*100,) for i in range(100)])
   writer.commit()
   wal=Path(str(p)+"-wal")
   self.assertTrue(wal.exists())
   main_size=p.stat().st_size
   r=inspect_local_storage(p,minimum_free_bytes=0,maximum_database_bytes=main_size,observed_at=NOW)
   self.assertGreater(r["wal_bytes"],0)
   self.assertGreater(r["database_footprint_bytes"],main_size)
   self.assertEqual(r["state"],"HOLD")
   self.assertIn("database_size_limit_exceeded_including_sidecars",r["reasons"])
   writer.close()

 def test_database_is_not_modified(self):
  with tempfile.TemporaryDirectory() as d:
   p=self.database(d)
   before=p.read_bytes()
   inspect_local_storage(p,minimum_free_bytes=0,expected_schema_version=4,observed_at=NOW)
   self.assertEqual(p.read_bytes(),before)


if __name__=="__main__":
 unittest.main()
