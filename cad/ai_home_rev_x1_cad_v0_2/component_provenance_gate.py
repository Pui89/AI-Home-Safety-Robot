"""Strict shared provenance gate for AI HOME component assembly inputs."""
from __future__ import annotations
from datetime import date, datetime
from pathlib import Path
import hashlib, re

def prohibited_origin(value):
    n=re.sub(r"[^a-z0-9]+"," ",str(value).strip().lower()).split()
    return ("china" in n or "prc" in n or "chn" in n or n in (["cn"],["hk"],["hkg"],["mo"],["mac"])
            or ("hong" in n and "kong" in n) or "macao" in n or "macau" in n
            or n==["people","s","republic","of","china"])

class ProvenanceGateError(ValueError): pass

def _require(ok,msg):
    if not ok: raise ProvenanceGateError(msg)

def _hash(path):
    h=hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda:f.read(1048576),b""): h.update(chunk)
    return h.hexdigest()

def _inside(base,raw,label):
    root=Path(base).resolve(); rel=Path(str(raw))
    _require(not rel.is_absolute() and ".." not in rel.parts,label+": path must remain inside CAD directory")
    path=(root/rel).resolve()
    _require(path.is_relative_to(root),label+": path escapes CAD directory")
    _require(path.is_file(),label+": evidence file missing")
    return path

def verify_evidence_record(record,base,kind,component,allow_test_fixtures=False):
    label=f"{component.get('id','unnamed')} {kind}"
    _require(isinstance(record,dict),label+": evidence record must be an object")
    required={"file","sha256","source_url","issuer","evidence_type","document_date","manufacturer","mpn","subject"}
    _require(required.issubset(record),label+": missing evidence metadata: "+", ".join(sorted(required-set(record))))
    _require(record["evidence_type"]==kind,label+": wrong evidence type")
    _require(record["manufacturer"]==component.get("manufacturer"),label+": manufacturer mismatch")
    _require(record["mpn"]==component.get("mpn"),label+": exact MPN mismatch")
    _require(isinstance(record["issuer"],str) and record["issuer"].strip(),label+": issuer missing")
    _require(isinstance(record["subject"],str) and record["subject"].strip(),label+": subject missing")
    _require(isinstance(record["source_url"],str) and record["source_url"].startswith("https://"),label+": HTTPS source URL required")
    fixture=record.get("test_fixture_only") is True
    if fixture:
        _require(allow_test_fixtures,label+": TEST_FIXTURE_ONLY evidence cannot enter production assembly")
        _require(record["issuer"]=="PUI89 TEST FIXTURE",label+": invalid test fixture issuer")
    else:
        try: date.fromisoformat(record["document_date"])
        except (TypeError,ValueError): raise ProvenanceGateError(label+": document_date must be YYYY-MM-DD")
        if kind=="lot_country_of_origin":
            for key in ("country_of_origin","manufacturing_site","lot_or_serial"):
                _require(isinstance(record.get(key),str) and record[key].strip(),label+": "+key+" required")
            _require(record["country_of_origin"]==component.get("country_of_origin"),label+": COO evidence does not match declared component COO")
            _require(not prohibited_origin(record["country_of_origin"]),label+": prohibited China/PRC origin")
        elif kind=="beneficial_ownership":
            _require(record.get("legal_entity")==component.get("manufacturer"),label+": legal entity does not match manufacturer")
            chain=record.get("beneficial_owner_chain")
            _require(isinstance(chain,list) and bool(chain) and all(isinstance(x,str) and x.strip() for x in chain),label+": beneficial owner/control chain incomplete")
            try: date.fromisoformat(record.get("as_of_date",""))
            except (TypeError,ValueError): raise ProvenanceGateError(label+": ownership as_of_date must be YYYY-MM-DD")
        elif kind=="founder_approval":
            _require(record.get("approved_by")=="PUI89 Founder",label+": approval must identify PUI89 Founder")
            _require(isinstance(record.get("approval_reference"),str) and record["approval_reference"].strip(),label+": Founder approval reference required")
            try: datetime.fromisoformat(record.get("approved_at_utc","").replace("Z","+00:00"))
            except (TypeError,ValueError): raise ProvenanceGateError(label+": approved_at_utc must be ISO-8601")
    digest=record["sha256"]
    _require(isinstance(digest,str) and re.fullmatch(r"[0-9a-fA-F]{64}",digest) is not None,label+": SHA-256 must be 64 hex characters")
    path=_inside(base,record["file"],label); actual=_hash(path)
    _require(actual.lower()==digest.lower(),label+": evidence SHA-256 mismatch")
    return {"file":str(record["file"]),"sha256":actual,"source_url":record["source_url"],
            "issuer":record["issuer"],"evidence_type":kind,"document_date":record["document_date"]}

def verify_component_evidence(component,base,allow_test_fixtures=False):
    required=("datasheet_evidence","step_evidence","origin_evidence","ownership_evidence","approval_evidence")
    missing=[x for x in required if not component.get(x)]
    _require(not missing,f"{component.get('id','unnamed')}: missing {', '.join(missing)}")
    origins=component["origin_evidence"]
    _require(isinstance(origins,list) and bool(origins),f"{component.get('id','unnamed')}: COO evidence list empty")
    return {
        "datasheet_evidence":verify_evidence_record(component["datasheet_evidence"],base,"manufacturer_datasheet",component,allow_test_fixtures),
        "step_evidence":verify_evidence_record(component["step_evidence"],base,"manufacturer_step",component,allow_test_fixtures),
        "origin_evidence":[verify_evidence_record(x,base,"lot_country_of_origin",component,allow_test_fixtures) for x in origins],
        "ownership_evidence":verify_evidence_record(component["ownership_evidence"],base,"beneficial_ownership",component,allow_test_fixtures),
        "approval_evidence":verify_evidence_record(component["approval_evidence"],base,"founder_approval",component,allow_test_fixtures),
    }
