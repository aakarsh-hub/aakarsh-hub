#!/usr/bin/env python3
"""Write "made with AI" INTO a finished video file, so a platform can read it by itself. The picture and the sound are not touched.

  pip install --break-system-packages c2pa-python
  python3 ai_mark.py in.mp4 out.mp4

Adds two markers: the IPTC note "trainedAlgorithmicMedia" (XMP) and a signed C2PA manifest that says the same.
The signature uses a certificate made on the spot and thrown away, so readers show the channel's name (There It Goes for a file with "_en" in its name, Never Noticed for the others), not a verified company.
Which files need it: STYLE.md "v20", Facebook AI label."""
import sys, struct, json, os, subprocess, tempfile
NAME = "There It Goes" if any("_en" in os.path.basename(a) for a in sys.argv[1:]) else "Never Noticed"
SRC = "http://cv.iptc.org/newscodes/digitalsourcetype/trainedAlgorithmicMedia"
XMP = ('<?xpacket begin="\ufeff" id="W5M0MpCehiHzreSzNTczkc9d"?><x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">'
       '<rdf:Description rdf:about="" xmlns:Iptc4xmpExt="http://iptc.org/std/Iptc4xmpExt/2008-02-29/" xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/">'
       '<Iptc4xmpExt:DigitalSourceType>%s</Iptc4xmpExt:DigitalSourceType><photoshop:Credit>Made with AI by %s</photoshop:Credit>'
       '</rdf:Description></rdf:RDF></x:xmpmeta><?xpacket end="w"?>' % (SRC, NAME)).encode("utf-8")
UUID = bytes.fromhex("BE7ACFCB97A942E89C71999491E3AFAC")


def certificate(d):
    r = lambda *a: subprocess.run(["openssl", *a], cwd=d, check=True, capture_output=True)
    open(os.path.join(d, "ca.cnf"), "w").write(CA); open(os.path.join(d, "ee.cnf"), "w").write(EE)
    r("ecparam", "-name", "prime256v1", "-genkey", "-noout", "-out", "ca.key"); r("req", "-x509", "-new", "-key", "ca.key", "-sha256", "-days", "3650", "-config", "ca.cnf", "-extensions", "v3", "-out", "ca.pem")
    r("ecparam", "-name", "prime256v1", "-genkey", "-noout", "-out", "ee.key"); r("req", "-new", "-key", "ee.key", "-subj", "/C=GB/O=%s/CN=%s video engine" % (NAME, NAME), "-out", "ee.csr")
    r("x509", "-req", "-in", "ee.csr", "-CA", "ca.pem", "-CAkey", "ca.key", "-CAcreateserial", "-days", "1000", "-sha256", "-extfile", "ee.cnf", "-out", "ee.pem"); r("pkcs8", "-topk8", "-nocrypt", "-in", "ee.key", "-out", "ee8.key")
    g = lambda n: open(os.path.join(d, n), "rb").read(); return g("ee.pem") + g("ca.pem"), g("ee8.key")


CA = """[req]
distinguished_name=dn
x509_extensions=v3
prompt=no
[dn]
C=GB
O=Never Noticed
CN=Never Noticed Root
[v3]
basicConstraints=critical,CA:TRUE
keyUsage=critical,keyCertSign,cRLSign
subjectKeyIdentifier=hash
"""
EE = """basicConstraints=critical,CA:FALSE
keyUsage=critical,digitalSignature
extendedKeyUsage=critical,emailProtection
subjectKeyIdentifier=hash
authorityKeyIdentifier=keyid,issuer
"""


def mark(src, out):
    import c2pa
    b = open(src, "rb").read(); man = {"claim_generator_info": [{"name": NAME, "version": "1.0"}], "title": os.path.basename(out),
        "assertions": [{"label": "c2pa.actions.v2", "data": {"actions": [{"action": "c2pa.created", "digitalSourceType": SRC, "softwareAgent": {"name": NAME + " video engine"}}]}}]}
    with tempfile.TemporaryDirectory() as d:
        x = os.path.join(d, "x.mp4"); open(x, "wb").write(b + struct.pack(">I4s", 24 + len(XMP), b"uuid") + UUID + XMP); chain, key = certificate(d)
        s = c2pa.Signer.from_info(c2pa.C2paSignerInfo(alg=c2pa.C2paSigningAlg.ES256 if hasattr(c2pa.C2paSigningAlg, "ES256") else b"es256", sign_cert=chain, private_key=key, ta_url=None))
        if os.path.exists(out): os.remove(out)
        with c2pa.Builder(json.dumps(man)) as bd: bd.sign_file(x, out, s)
    state = json.loads(c2pa.Reader(out).json()).get("validation_state"); note = XMP[60:200] in open(out, "rb").read(); print(f"{out}: signed manifest {state}, note in file {note}"); return state == "Valid" and note


if __name__ == "__main__":
    if len(sys.argv) != 3: raise SystemExit(__doc__)
    raise SystemExit(0 if mark(sys.argv[1], sys.argv[2]) else "the marker was not written correctly")
