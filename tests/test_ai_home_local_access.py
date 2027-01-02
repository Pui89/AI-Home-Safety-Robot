import sqlite3,tempfile,unittest
from pathlib import Path
from pui89_home.local_access import LocalAccessManager
NOW="2026-12-31T12:00:00+07:00"
class LocalAccessTests(unittest.TestCase):
 def manager(self): return LocalAccessManager(iterations=100000)
 def owner(self,m): m.bootstrap_owner("owner","long-test-password-123",now=NOW); return m.authenticate("owner","long-test-password-123",now=NOW)
 def test_owner_bootstrap_and_login(self):
  m=self.manager(); s=self.owner(m); self.assertEqual(s["role"],"owner"); self.assertTrue(m.authorize(s["session_token"],"owner",now=NOW)); m.close()
 def test_bootstrap_is_one_time(self):
  m=self.manager(); self.owner(m)
  with self.assertRaises(ValueError): m.bootstrap_owner("other","long-test-password-123",now=NOW)
  m.close()
 def test_short_password_rejected(self):
  m=self.manager()
  with self.assertRaises(ValueError): m.bootstrap_owner("owner","short",now=NOW)
  m.close()
 def test_wrong_password_rejected(self):
  m=self.manager(); m.bootstrap_owner("owner","long-test-password-123",now=NOW)
  self.assertIsNone(m.authenticate("owner","wrong-password-000",now=NOW)); m.close()
 def test_unknown_user_rejected(self):
  m=self.manager(); self.assertIsNone(m.authenticate("ghost","long-test-password-123",now=NOW)); m.close()
 def test_owner_creates_roles(self):
  m=self.manager(); o=self.owner(m)
  m.create_user(o["session_token"],"op","operator-password-123","operator",now=NOW)
  m.create_user(o["session_token"],"viewer","viewer-password-123","read_only",now=NOW)
  self.assertEqual(m.authenticate("op","operator-password-123",now=NOW)["role"],"operator")
  self.assertEqual(m.authenticate("viewer","viewer-password-123",now=NOW)["role"],"read_only"); m.close()
 def test_role_hierarchy(self):
  m=self.manager(); o=self.owner(m); m.create_user(o["session_token"],"v","viewer-password-123","read_only",now=NOW)
  v=m.authenticate("v","viewer-password-123",now=NOW)
  self.assertIsNotNone(m.authorize(v["session_token"],"read_only",now=NOW))
  self.assertIsNone(m.authorize(v["session_token"],"operator",now=NOW)); m.close()
 def test_non_owner_cannot_create_users(self):
  m=self.manager(); o=self.owner(m); m.create_user(o["session_token"],"op","operator-password-123","operator",now=NOW)
  op=m.authenticate("op","operator-password-123",now=NOW)
  with self.assertRaises(PermissionError): m.create_user(op["session_token"],"x","another-password-123","read_only",now=NOW)
  m.close()
 def test_session_expiry(self):
  m=self.manager(); o=self.owner(m)
  self.assertIsNone(m.authorize(o["session_token"],"owner",now="2026-12-31T13:00:00+07:00")); m.close()
 def test_session_revocation(self):
  m=self.manager(); o=self.owner(m); self.assertTrue(m.revoke_session(o["session_token"],o["session_token"],now=NOW))
  self.assertIsNone(m.authorize(o["session_token"],"owner",now=NOW)); m.close()
 def test_owner_revokes_all_sessions(self):
  m=self.manager(); o=self.owner(m); m.create_user(o["session_token"],"op","operator-password-123","operator",now=NOW)
  s=m.authenticate("op","operator-password-123",now=NOW); self.assertEqual(m.revoke_user_sessions("op",o["session_token"],now=NOW),1)
  self.assertIsNone(m.authorize(s["session_token"],"operator",now=NOW)); m.close()
 def test_revoked_actor_cannot_revoke_other_session(self):
  m=self.manager(); o=self.owner(m); m.create_user(o["session_token"],"op","operator-password-123","operator",now=NOW)
  s=m.authenticate("op","operator-password-123",now=NOW); m.revoke_session(s["session_token"],s["session_token"],now=NOW)
  self.assertFalse(m.revoke_session(o["session_token"],s["session_token"],now=NOW)); m.close()
 def test_password_and_token_not_stored_in_plaintext(self):
  with tempfile.TemporaryDirectory() as d:
   path=str(Path(d)/"access.db"); m=LocalAccessManager(path,iterations=100000); s=self.owner(m); m.close()
   db=sqlite3.connect(path); row=db.execute("SELECT salt,password_hash FROM users").fetchone(); digest=db.execute("SELECT token_hash FROM sessions").fetchone()[0]
   self.assertNotIn(b"long-test-password-123",row[0]+row[1]); self.assertNotEqual(digest,s["session_token"]); db.close()
 def test_invalid_ttl_rejected(self):
  m=self.manager(); m.bootstrap_owner("owner","long-test-password-123",now=NOW)
  self.assertIsNone(m.authenticate("owner","long-test-password-123",now=NOW,ttl_seconds=10)); m.close()
 def test_timezone_naive_timestamp_rejected(self):
  m=self.manager()
  with self.assertRaises(ValueError): m.bootstrap_owner("owner","long-test-password-123",now="2026-12-31T12:00:00")
  m.close()
 def test_audit_excludes_password_and_token(self):
  m=self.manager(); s=self.owner(m); rows=m.audit_history()
  self.assertNotIn(s["session_token"],str(rows)); self.assertNotIn("long-test-password-123",str(rows)); m.close()
if __name__=="__main__": unittest.main()
