"""从固定上游源码、官方前置和本目录增量，在本机复原 R82 JAR。"""
import argparse
import hashlib
import json
import zipfile
from pathlib import Path

base = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("upstream",type=Path)
parser.add_argument("dependency",type=Path)
parser.add_argument("--output",type=Path)
args = parser.parse_args()
manifest = json.loads((base/"组装清单.json").read_bytes())
extra = json.loads((base/"工艺联动清单.json").read_bytes())
if extra["base_sha256"] != manifest["sha256"] or manifest["files"].keys() & extra["files"].keys():
    raise ValueError("工艺联动修订与基线不匹配")
manifest["files"].update(extra["files"])
manifest["sha256"] = extra["sha256"]
def digest(path, algorithm):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream,algorithm).hexdigest()
if digest(args.upstream,"sha256") != manifest["upstream_sha256"]:
    raise ValueError("上游源码 ZIP 与锁定提交不匹配")
if digest(args.dependency,"sha512") != manifest["dependency_sha512"]:
    raise ValueError("Forge Config API Port JAR 与官方版本不匹配")
output = args.output or Path(manifest["filename"])
if output.exists():
    if digest(output,"sha256")==manifest["sha256"]:
        print("已核验",output,manifest["sha256"])
        raise SystemExit()
    raise FileExistsError(output)
import tempfile
with tempfile.TemporaryDirectory(dir=output.resolve().parent) as tmp:
    candidate=Path(tmp)/"candidate.jar"
    with zipfile.ZipFile(args.upstream) as source, zipfile.ZipFile(args.dependency) as dep, zipfile.ZipFile(base/"移植增量.zip") as delta, zipfile.ZipFile(base/"工艺联动修订.zip") as arts, zipfile.ZipFile(candidate,"w") as jar:
        archives={"source":source,"dependency":dep,"delta":delta,"arts":arts}
        for name,(origin,key,expected) in sorted(manifest["files"].items()):
            data=archives[origin].read(key)
            if hashlib.sha256(data).hexdigest()!=expected:
                raise ValueError(name)
            entry=zipfile.ZipInfo(name,(2026,1,1,0,0,0))
            entry.compress_type=zipfile.ZIP_DEFLATED
            jar.writestr(entry,data)
    if digest(candidate,"sha256")!=manifest["sha256"]:
        # Deflate encoders can differ across Python distributions. Check the member manifest.
        with zipfile.ZipFile(candidate) as jar:
            if set(jar.namelist())!=set(manifest["files"]) or any(hashlib.sha256(jar.read(n)).hexdigest()!=row[2] for n,row in manifest["files"].items()):
                raise ValueError("成品成员校验失败")
        print("所有成员一致，本机压缩器产生的归档哈希不同")
    candidate.replace(output)
print(output, digest(output,"sha256"))
