"""Offline local authentication and role/session controls (no cloud dependency)."""
from __future__ import annotations
from datetime import datetime, timedelta
import hashlib, hmac, re, secrets, sqlite3

_ROLES={"read_only":1,"operator":2,"owner":3}
_USER=re.compile(r"^[A-Za-z0-9_.@-]{1,64}$")

def _parse_time(value):
    if not isinstance(value,str) or not value: return None
    try: result=datetime.fromisoformat(value.replace("Z","+00:00"))
    except ValueError: return None
    return result if result.tzinfo is not None and result.utcoffset() is not None else None

class LocalAccessManager:
    """Stores salted PBKDF2 hashes and SHA-256 session-token digests in SQLite."""
    def __init__(self,path=":memory:",*,iterations=310_000):
        if isinstance(iterations,bool) or not isinstance(iterations,int) or not 100_000<=iterations<=2_000_000:
            raise ValueError("PBKDF2 iterations outside safe configured range")
        self.iterations=iterations
        self.db=sqlite3.connect(path)
        self.db.execute("PRAGMA foreign_keys=ON")
        self.db.executescript("""
        CREATE TABLE IF NOT EXISTS users(user_id TEXT PRIMARY KEY,salt BLOB NOT NULL,password_hash BLOB NOT NULL,role TEXT NOT NULL,created_at TEXT NOT NULL);
        CREATE TABLE IF NOT EXISTS sessions(token_hash TEXT PRIMARY KEY,user_id TEXT NOT NULL REFERENCES users(user_id),issued_at TEXT NOT NULL,expires_at TEXT NOT NULL,revoked INTEGER NOT NULL DEFAULT 0);
        CREATE TABLE IF NOT EXISTS audit(seq INTEGER PRIMARY KEY AUTOINCREMENT,user_id TEXT,action TEXT NOT NULL,at TEXT NOT NULL);
        """)
        self.db.commit()
    @staticmethod
    def _validate(user_id,password):
        if not isinstance(user_id,str) or not _USER.fullmatch(user_id): raise ValueError("invalid local user id")
        if not isinstance(password,str) or not 12<=len(password)<=1024: raise ValueError("password length must be 12-1024")
    def _derive(self,password,salt):
        return hashlib.pbkdf2_hmac("sha256",password.encode("utf-8"),salt,self.iterations)
    def _audit(self,user_id,action,now):
        self.db.execute("INSERT INTO audit(user_id,action,at) VALUES(?,?,?)",(user_id,action,now))
    def bootstrap_owner(self,user_id,password,*,now):
        self._validate(user_id,password)
        if _parse_time(now) is None: raise ValueError("timezone-aware timestamp required")
        if self.db.execute("SELECT 1 FROM users LIMIT 1").fetchone(): raise ValueError("bootstrap already completed")
        salt=secrets.token_bytes(16)
        self.db.execute("INSERT INTO users VALUES(?,?,?,?,?)",(user_id,salt,self._derive(password,salt),"owner",now))
        self._audit(user_id,"OWNER_BOOTSTRAPPED",now); self.db.commit()
        return user_id
    def _lookup_session(self,token,now):
        current=_parse_time(now)
        if current is None or not isinstance(token,str) or len(token)<32: return None
        digest=hashlib.sha256(token.encode()).hexdigest()
        row=self.db.execute("SELECT s.user_id,s.expires_at,s.revoked,u.role FROM sessions s JOIN users u USING(user_id) WHERE s.token_hash=?",(digest,)).fetchone()
        if row is None or row[2]!=0: return None
        expiry=_parse_time(row[1])
        if expiry is None or current>=expiry: return None
        return {"user_id":row[0],"expires_at":row[1],"role":row[3],"digest":digest}
    def authenticate(self,user_id,password,*,now,ttl_seconds=900):
        current=_parse_time(now)
        if current is None or not isinstance(user_id,str) or not isinstance(password,str): return None
        if isinstance(ttl_seconds,bool) or not isinstance(ttl_seconds,int) or not 60<=ttl_seconds<=86400: return None
        row=self.db.execute("SELECT salt,password_hash,role FROM users WHERE user_id=?",(user_id,)).fetchone()
        if row is None:
            self._derive(password,b"pui89-dummy-salt")
            return None
        if not hmac.compare_digest(self._derive(password,row[0]),row[1]): return None
        token=secrets.token_urlsafe(32)
        expiry=(current+timedelta(seconds=ttl_seconds)).isoformat()
        digest=hashlib.sha256(token.encode()).hexdigest()
        self.db.execute("INSERT INTO sessions VALUES(?,?,?,?,0)",(digest,user_id,now,expiry))
        self._audit(user_id,"SESSION_CREATED",now); self.db.commit()
        return {"session_token":token,"user_id":user_id,"role":row[2],"expires_at":expiry}
    def authorize(self,token,required_role,*,now):
        if required_role not in _ROLES: return None
        s=self._lookup_session(token,now)
        if s is None or _ROLES[s["role"]]<_ROLES[required_role]: return None
        return {k:s[k] for k in ("user_id","role","expires_at")}
    def create_user(self,actor_token,user_id,password,role,*,now):
        if self.authorize(actor_token,"owner",now=now) is None: raise PermissionError("owner session required")
        self._validate(user_id,password)
        if role not in _ROLES: raise ValueError("unsupported role")
        salt=secrets.token_bytes(16)
        self.db.execute("INSERT INTO users VALUES(?,?,?,?,?)",(user_id,salt,self._derive(password,salt),role,now))
        self._audit(user_id,"LOCAL_USER_CREATED:"+role,now); self.db.commit()
        return user_id
    def revoke_session(self,token,actor_token,*,now):
        actor=self._lookup_session(actor_token,now); target=self._lookup_session(token,now)
        if actor is None or target is None: return False
        if actor["role"]!="owner" and actor["user_id"]!=target["user_id"]: return False
        self.db.execute("UPDATE sessions SET revoked=1 WHERE token_hash=?",(target["digest"],))
        self._audit(target["user_id"],"SESSION_REVOKED",now); self.db.commit()
        return True
    def revoke_user_sessions(self,user_id,actor_token,*,now):
        if self.authorize(actor_token,"owner",now=now) is None: raise PermissionError("owner session required")
        if not self.db.execute("SELECT 1 FROM users WHERE user_id=?",(user_id,)).fetchone(): return 0
        cur=self.db.execute("UPDATE sessions SET revoked=1 WHERE user_id=? AND revoked=0",(user_id,))
        self._audit(user_id,"ALL_SESSIONS_REVOKED",now); self.db.commit()
        return cur.rowcount
    def audit_history(self):
        return self.db.execute("SELECT user_id,action,at FROM audit ORDER BY seq").fetchall()
    def close(self): self.db.close()
