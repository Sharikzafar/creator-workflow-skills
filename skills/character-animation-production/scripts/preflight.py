#!/usr/bin/env python3
"""Local read-only checks; never authorize anything or trigger services."""
import argparse, hashlib, json, pathlib, re, sys
STAGES={"art":["story"],"motion":["story","character","voice"],"final":["story","character","voice","motion","production"],"publish":["story","character","voice","motion","production","finalQa","publish"]}
OWNER={"story","character","voice","motion","production","publish"}
def check(doc,root,stage):
    root=pathlib.Path(root).resolve()
    errors=[]
    def need(ok,msg):
        if not ok: errors.append(msg)
    need(doc.get("schemaVersion")==1,"unsupported schema")
    need(doc.get("mediaMode")=="local-no-metered","local-only preflight; metered requires separate explicit scope and offline validation")
    need(bool(doc.get("project") and doc.get("episode")),"missing project/episode")
    def evidence(obj,label):
        path=obj.get("path"); sha=obj.get("sha256")
        if not isinstance(path,str) or not isinstance(sha,str) or not re.fullmatch(r"[0-9a-f]{64}",sha): errors.append(label+": evidence path/hash missing"); return
        p=(root/path).resolve()
        if not p.is_relative_to(root) or not p.is_file(): errors.append(label+": evidence path absent or escapes episode directory"); return
        with p.open("rb") as f:
            h=hashlib.sha256()
            for chunk in iter(lambda:f.read(1024*1024),b""):h.update(chunk)
        need(h.hexdigest()==sha,label+": evidence digest mismatch")
    gates=doc.get("gates",{})
    names=STAGES[stage].copy()
    if doc.get("requireAuthenticity"): names.insert(1,"authenticity")
    for name in names:
        gate=gates.get(name,{})
        expected="owner_approved" if name in OWNER else "review_passed"
        need(gate.get("status")==expected,name+": "+expected+" required")
        need(isinstance(gate.get("reviewRef"),str) and bool(gate["reviewRef"].strip()),name+": actual conversation or review reference required")
        evidence(gate.get("evidence",{}),name)
    if stage in ("motion","final","publish"):
        chars=doc.get("characters",[])
        ids=[c.get("id") for c in chars]
        need(bool(ids) and len(ids)==len(set(ids)) and all(ids),"character IDs missing/duplicated")
        versions={c.get("id"):c.get("version") for c in chars}
        need(all(isinstance(v,str) and v and "UNAPPROVED" not in v.upper() for v in versions.values()),"character version not pinned")
        assets=doc.get("assets",[])
        need(bool(assets),"no assets registered")
        for a in assets:
            need(bool(a.get("id") and a.get("origin") and a.get("license")),"asset rights/origin missing")
            evidence(a.get("evidence",{}),"asset "+str(a.get("id")))
        shots=doc.get("shots",[])
        need(bool(shots),"no shot plan")
        seen=set(); prior=0
        for s in shots:
            sid=s.get("id"); need(bool(sid) and sid not in seen,"shot ID missing or duplicate"); seen.add(sid)
            ti=s.get("in_sec"); to=s.get("out_sec")
            valid=type(ti) in (float,int) and type(to) in (float,int) and 0<=ti<to<10000
            need(valid and ti>=prior,sid.__str__()+": shot time invalid/overlap")
            if valid:prior=to
            need(s.get("timingStatus")=="measured",str(sid)+": timing unmeasured")
            refs=s.get("characters",{})
            need(bool(refs) and all(k in versions and versions[k]==v for k,v in refs.items()),str(sid)+": character version mismatch")
            need(all(s.get(k) for k in ("purpose","bodyAction","faceEyeLine","propContact","camera","sound")),str(sid)+": incomplete acting plan")
            if s.get("line"):
                need(s.get("speaker") in refs and bool(s.get("listenerReaction")),str(sid)+": missing speaker/listener acting")
        if stage=="publish":evidence(doc.get("master",{}),"final master")
    return errors
def main():
    p=argparse.ArgumentParser();p.add_argument("manifest",type=pathlib.Path);p.add_argument("--stage",choices=STAGES,required=True);a=p.parse_args()
    try:
        d=json.loads(a.manifest.read_text());errors=check(d,a.manifest.resolve().parent,a.stage)
    except Exception as e:errors=["invalid manifest: "+str(e)]
    print(json.dumps({"stage":a.stage,"status":"BLOCKED" if errors else "STRUCTURE_PASS_REQUIRES_HUMAN_VERIFICATION","errors":errors},indent=2))
    return 2 if errors else 0
if __name__=="__main__":sys.exit(main())
