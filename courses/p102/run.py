#!/usr/bin/env python3
"""Local P102 learning runner; never qualifies an original H100 course run."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import uuid

ROOT = Path(__file__).resolve().parents[1]
MODULES = (
    "gpu-fundamentals", "gpu-optimizations", "llm-inference",
    "llm-training", "custom-cuda-kernels", "advanced-gpu-communication",
)
# Keep the original lab IDs; any unlisted ID is explicitly unsupported.
PYTHON = {
    "gpu-fundamentals": "01 03 04 05 07 10 12",
    "gpu-optimizations": "01 02 04 05 07 12 19 20",
    "llm-inference": "08 09 17 18 23 25 26 29",
    "llm-training": "01 02 05 06 07 13 14 24 25 26 30 31",
}
CPU = {"llm-inference": "16 27 28 35 36", "llm-training": "32"}
NATIVE = "01 02 03 04 05 06 07 11 12"
PARTIAL_NATIVE = "08 09"
PARTIAL_PYTHON = {
    "gpu-fundamentals": "02",
    "gpu-optimizations": "10 16",
    "llm-inference": "24 32",
    "llm-training": "21",
}
# Two local ranks only, explicitly NOT a two-node fabric. No 8/16-rank guard removal.
DUAL = "08 12 13 15 16 17 18 19 20 21 23 24"
ORIGINAL_CPU = {("llm-inference", "35"), ("llm-inference", "36"), ("llm-training", "32")}
EXTRAS = {("llm-inference", x) for x in "09 16 17 18".split()} | {
    ("llm-training", "05"), ("llm-training", "07")
}

@dataclass(frozen=True)
class Lab:
    module: str
    number: str
    path: Path
    mode: str
    note: str

def mode_for(module, number):
    if number in CPU.get(module, "").split():
        return "cpu"
    if number in PYTHON.get(module, "").split():
        return "python"
    if number in PARTIAL_PYTHON.get(module, "").split():
        return "python-partial"
    if module == "custom-cuda-kernels":
        if number in NATIVE.split():
            return "native"
        if number in PARTIAL_NATIVE.split():
            return "native-partial"
    if module == "advanced-gpu-communication" and number in DUAL.split():
        return "dual"
    return "unsupported"

def catalog():
    result = []
    for module in MODULES:
        for path in sorted((ROOT / module / "labs").glob("[0-9][0-9]_*")):
            if path.suffix not in (".cu", ".py"):
                continue
            num = path.name[:2]
            mode = mode_for(module, num)
            note = {
                "cpu": "CPU mechanism; no GPU performance claim",
                "python": "FP32-compatible mechanism; no Hopper or NCU evidence",
                "python-partial": "partial mechanism; missing original precision/backend",
                "native": "SM61 native CUDA; no Hopper or NCU evidence",
                "native-partial": "partial mechanism; no cp.async or SM80 CUTLASS path",
                "dual": "conditional two idle local GPUs; not two-node fabric",
                "unsupported": "not runnable by this adapter; read original lesson and track gap",
            }[mode]
            if (module, num) == ("gpu-fundamentals", "08"):
                note = "CUPTI_ERROR_CMP_DEVICE_NOT_SUPPORTED: P102 cannot collect required CUDA profiler activity"
            if (module, num) in EXTRAS:
                note += "; requires model/framework extras and network"
            result.append(Lab(module, num, path, mode, note))
    return result

def lookup(module, number):
    number = str(number).zfill(2)
    matches = [x for x in catalog() if x.module == module and x.number == number]
    if len(matches) != 1:
        raise ValueError(f"Unknown lab {module}/{number}; use list")
    return matches[0]

PY_CHECK = '''def require_course_gpu(torch: Any) -> dict[str, Any]:
    if not torch.cuda.is_available():
        raise SystemExit("P102 adapter: CUDA unavailable")
    expected = int(os.environ.get("P102_EXPECTED_GPU_COUNT", "1"))
    if torch.cuda.device_count() != expected:
        raise SystemExit(f"P102 adapter expected {expected} visible GPU(s)")
    if expected == 2:
        torch.cuda.set_device(int(os.environ["LOCAL_RANK"]))
    props = torch.cuda.get_device_properties(torch.cuda.current_device())
    if (props.major, props.minor) != (6, 1) or "P102-100" not in props.name:
        raise SystemExit(f"P102 adapter requires P102-100 SM61; detected {props.name}")
    # Execute a real operation, not just a version or device-name check.
    if (torch.arange(4, device="cuda") + 1).cpu().tolist() != [1, 2, 3, 4]:
        raise SystemExit("P102 CUDA smoke failed")
    return {
        "gpu_family": props.name,
        "compute_capability": f"{props.major}.{props.minor}",
        "memory_gib": round(props.total_memory / 2**30, 1),
        "torch_version": torch.__version__,
        "cuda_version": torch.version.cuda,
        "adapted_precision": os.environ.get("P102_DTYPE_SCOPE", "fp32"),
        "original_course_qualified": False,
        "execution_scope": "single-host",
    }


'''
CPP_CHECK = '''inline cudaDeviceProp require_course_gpu() {
  int count = 0;
  CUDA_CHECK(cudaGetDeviceCount(&count));
  if (count != 1) throw std::runtime_error("P102 adapter expected one visible GPU");
  cudaDeviceProp properties{};
  CUDA_CHECK(cudaGetDeviceProperties(&properties, 0));
  const std::string name(properties.name);
  if (properties.major != 6 || properties.minor != 1 || name.find("P102-100") == std::string::npos)
    throw std::runtime_error("P102 adapter requires P102-100 SM61");
  std::cout << "gpu_name=" << name << "\\ngpu_compute_capability=6.1\\noriginal_course_qualified=false\\n";
  return properties;
}

'''

def replace_function(text, name, replacement):
    expression = rf"(?ms)^def {re.escape(name)}\([^\n]*\).*?(?=^def |\Z)"
    updated, count = re.subn(expression, lambda _: replacement, text)
    if count != 1:
        raise ValueError(f"Expected one function {name}, found {count}")
    return updated

def edit(path, transform):
    original = path.read_text()
    updated = transform(original)
    if updated != original:
        path.write_text(updated)

def adapt_python(item, labs):
    # The upstream sources are untouched. Prepared copies are kept with each
    # run, so the exact implementation is inspectable and reproducible.
    for p in labs.glob("*common.py"):
        if "def require_course_gpu(" in p.read_text():
            edit(p, lambda s: replace_function(s, "require_course_gpu", PY_CHECK))
    evidence = labs / "course_evidence.py"
    edit(evidence, lambda s: replace_function(s,"gpu_family",'''def gpu_family(name: str) -> str:
    if "P102-100" not in name or "MIG" in name.upper():
        raise ValueError(f"Expected P102-100, detected {name!r}")
    return name


''').replace('result = dict(payload)','result = dict(payload)\n    result["schema"] = "gpu-course-p102-result/v1"\n    result["original_course_qualified"] = False\n    result["adapter"] = "p102-local/v1"\n    result["execution_scope"] = "single-host"'))
    target = labs / item.path.name
    if item.mode == "cpu":
        if (item.module,item.number) not in ORIGINAL_CPU:
            edit(target, lambda s: s.replace("    torch = load_torch()\n","").replace("environment = require_course_gpu(torch)", 'environment = {"device": "cpu", "python_version": __import__("platform").python_version(), "original_course_qualified": False}'))
        return
    # FP32 is the baseline for Pascal; disable BF16 autocast, keep original
    # mathematical reference checks, and record explicitly that precision differs.
    def fp32(s):
        return (s.replace('torch.autocast(device_type="cuda", dtype=torch.bfloat16)', 'torch.autocast(device_type="cuda", enabled=False)')
                .replace("torch.bfloat16","torch.float32")
                .replace("bf16=True","P102_LOW_PRECISION_DISABLED")
                .replace("bf16-forward-fp32-parameters","fp32-forward-fp32-parameters")
                .replace('dtype="bfloat16"','dtype="float32"')
                .replace("BF16","FP32").replace("bf16","fp32").replace("P102_LOW_PRECISION_DISABLED","bf16=False"))
    # For partial precision comparisons, explicitly keep FP16 controls; don't
    # relabel a duplicate FP32 measurement as BF16/TF32.
    if item.module == "gpu-fundamentals" and item.number == "02":
        edit(target, lambda s: s.replace('        ("tf32_high", torch.float32, "high"),\n','').replace('        ("bf16", torch.bfloat16, "high"),\n','').replace('("fp16", torch.float16, "high")','("fp16", torch.float16, "highest")'))
    elif item.module == "gpu-optimizations" and item.number == "10":
        edit(target, lambda s: s.replace('torch.bfloat16','torch.float16').replace('bf16','fp16').replace('BF16','FP16'))
    elif item.module == "llm-training" and item.number == "21":
        edit(target, lambda s: s.replace('        "bf16": torch.bfloat16,\n','').replace('(("bf16", torch.bfloat16), ("fp16", torch.float16))','(("fp16", torch.float16),)').replace('bf16_and_fp16_match_fp32_within_declared_thresholds','fp16_matches_fp32_within_declared_thresholds'))
    else:
        edit(target, fp32)
        # Shared workload modules can themselves choose BF16.
        for p in labs.glob("*.py"):
            if not p.name[0].isdigit() and p.name not in {"common.py","course_evidence.py"}:
                edit(p, fp32)
    if (item.module, item.number) == ("llm-inference", "26"):
        # The FP32 probe occupies four bytes per value, not the original BF16 two.
        def kv_capacity(s):
            probe = '    probe = torch.empty((2, 32, 8, 128), device="cuda", dtype=torch.float32)\n'
            replacements = ((probe, ""), ("    cases = {}\n", probe + "    dtype_bytes = probe.element_size()\n    cases = {}\n"),
                            ("kv_bytes_per_token(32, kv_heads, 128, 2)", "kv_bytes_per_token(32, kv_heads, 128, dtype_bytes)"),
                            ('"dtype_bytes": 2', '"dtype_bytes": dtype_bytes'),
                            ("kv_bytes_per_token(32, 8, 128, 2)", "kv_bytes_per_token(32, 8, 128, dtype_bytes)"))
            for old, new in replacements:
                if s.count(old) != 1:
                    raise ValueError("Unexpected KV capacity source")
                s = s.replace(old, new, 1)
            return s
        edit(target, kv_capacity)
    if item.module == "gpu-fundamentals" and item.number == "12":
        edit(target, lambda s: s.replace('            "nvidia-smi",', '            "nvidia-smi",\n            "--id=" + __import__("os").environ["P102_PHYSICAL_GPU"],'))
    if item.mode == "dual":
        edit(target, lambda s: s.replace('"node_count": 2','"node_count": 1').replace('"node_count":2','"node_count":1'))

def prepare(item, directory):
    if item.mode == "unsupported":
        raise ValueError(item.note)
    destination = Path(directory) / "labs"
    shutil.copytree(item.path.parent, destination, ignore=shutil.ignore_patterns("__pycache__", "*.pyc"))
    if item.mode.startswith("native"):
        common = destination / "common.cuh"
        def native_header(s):
            s, n = re.subn(r"(?ms)^inline cudaDeviceProp require_course_gpu\(\) \{.*?(?=^class EventTimer)",lambda _:CPP_CHECK,s)
            if n != 1:
                raise ValueError("Unexpected common.cuh preflight")
            return s.replace("gpu-course-result/v1","gpu-course-p102-result/v1")
        edit(common, native_header)
        edit(destination / item.path.name, lambda s:s.replace("course_checks=passed","p102_checks=passed").replace("gpu-course-result/v1","gpu-course-p102-result/v1"))
        if item.number == "09":
            # Retain the real cuBLAS/kernel baseline and deliberately label the
            # unavailable SM80 CUTLASS comparison as not run.
            def cutlass_scope(s):
                old = '    std::cerr << "ERROR: required CUTLASS fused epilogue was not built; configure "\n                 "with COURSE_ENABLE_CUTLASS=ON and the reviewed CUTLASS_ROOT\\n";\n    return 3;'
                if old not in s:
                    raise ValueError("Unexpected CUTLASS fallback")
                return s.replace(old, '    std::cout << "cutlass_fused_correctness=not_run\\ncomparison_scope=cublas_fp32_baseline_only\\n";')
            edit(destination / item.path.name, cutlass_scope)
    else:
        adapt_python(item,destination)
    return destination / item.path.name

GPU_UUID_RE = re.compile(r"GPU-[0-9a-fA-F]{8}(?:-[0-9a-fA-F]{4}){3}-[0-9a-fA-F]{12}")

def query_gpus():
    command = ["nvidia-smi", "--query-gpu=index,name,memory.total,memory.free,uuid", "--format=csv,noheader,nounits"]
    rows = {}
    for line in subprocess.check_output(command,text=True,timeout=15).splitlines():
        index,name,total,free,board_uuid = [x.strip() for x in line.split(",")]
        if not GPU_UUID_RE.fullmatch(board_uuid) or int(index) in rows:
            raise ValueError("Unconfirmed GPU identity from nvidia-smi")
        rows[int(index)] = (name,int(total),int(free),board_uuid)
    if len({x[3] for x in rows.values()}) != len(rows):
        raise ValueError("Duplicate GPU UUID in nvidia-smi inventory")
    return rows

def check_selection(rows, selection, expected):
    if len(selection)!=expected or len(set(selection))!=expected:
        raise ValueError(f"Expected {expected} distinct physical GPU(s)")
    selected = []
    for index in selection:
        if index not in rows:
            raise ValueError(f"Unknown physical GPU {index}")
        name,total,free,board_uuid=rows[index]
        if not GPU_UUID_RE.fullmatch(board_uuid) or sum(r[3] == board_uuid for r in rows.values()) != 1:
            raise ValueError("Selected GPU identity is unconfirmed")
        if "P102-100" not in name or "MIG" in name:
            raise ValueError(f"GPU {index} is not a full P102-100")
        if free < .90 * total:
            raise ValueError(f"GPU {index} has {free}/{total} MiB free; refusing to interfere with a busy card")
        selected.append(board_uuid)
    return selected

def recheck_selection(rows, selected_uuids):
    # NVML display indices and CUDA ordinals can differ. Preserve board identity.
    indices = []
    for board_uuid in selected_uuids:
        matches = [index for index,row in rows.items() if row[3] == board_uuid]
        if len(matches) != 1:
            raise ValueError("Selected GPU disappeared or identity is ambiguous")
        indices.append(matches[0])
    if check_selection(rows,indices,len(selected_uuids)) != list(selected_uuids):
        raise ValueError("Selected GPU identity changed")

def effective_environment(selection,item=None):
    if any(not isinstance(x,str) or not GPU_UUID_RE.fullmatch(x) for x in selection) or len(set(selection)) != len(selection):
        raise ValueError("CUDA launch requires distinct full GPU UUIDs, not numeric indices")
    # Airgap from ambient cluster settings and credentials. Inherit networking
    # settings for model downloads but never serialize them into evidence.
    env = {k:v for k,v in os.environ.items() if not k.startswith(("COURSE_","SLURM_","P102_")) and k not in {"RANK","WORLD_SIZE","LOCAL_RANK","LOCAL_WORLD_SIZE","MASTER_ADDR","MASTER_PORT"}}
    env.update(CUDA_VISIBLE_DEVICES=",".join(map(str, selection)),P102_EXPECTED_GPU_COUNT=str(len(selection)),CUDA_CACHE_DISABLE="1",PYTHONDONTWRITEBYTECODE="1")
    if selection:
        env["P102_PHYSICAL_GPU"]=str(selection[0])
    if item is not None and (item.module,item.number) == ("llm-training","24"):
        # Deterministic cuBLAS on CUDA >= 10.2 requires the workspace setting before import.
        env["CUBLAS_WORKSPACE_CONFIG"] = ":4096:8"
    return env

def find_nvtx(candidates):
    for path in candidates:
        if (path / "nvtx3" / "nvToolsExt.h").is_file():
            return path
    raise ValueError("NVTX3 header missing: supply --nvtx-include with a directory containing nvtx3/nvToolsExt.h")

def command_for(item,target,args,folder):
    variant = []
    if (item.module,item.number) in {("custom-cuda-kernels","12"),("gpu-optimizations","09"),("llm-inference","32"),("llm-training","31")}:
        variant=["--variant-order","baseline-first"]
    if item.mode.startswith("native"):
        nvcc=Path(args.cuda_home)/"bin"/"nvcc"
        version=subprocess.check_output([str(nvcc),"--version"],text=True)
        if "release 12." not in version:
            raise ValueError("Choose a CUDA 12.x toolkit with SM61 offline compiler support")
        binary=folder/"lab"
        flags=["-lcublas"] if item.number=="09" else []
        paths=([Path(args.nvtx_include)] if args.nvtx_include else
               [Path(args.cuda_home)/"include",Path(args.cuda_home)/"targets/x86_64-linux/include",
                *sorted(Path("/usr/local/cuda-12.5").glob("nsight-systems-*/target-linux-x64/nvtx/include"))])
        nvtx=find_nvtx(paths)
        compile_cmd=[str(nvcc),"-std=c++20","-arch=sm_61","-O2","--expt-relaxed-constexpr","--resource-usage","-I",str(nvtx),str(target),"-o",str(binary),*flags]
        subprocess.run(compile_cmd,cwd=folder,check=True,timeout=args.timeout)
        return [str(binary),"--workload",args.workload,*variant]
    prefix=[args.python]
    if item.mode=="dual":
        prefix += ["-m","torch.distributed.run","--standalone","--nnodes=1","--nproc-per-node=2"]
    cmd=[*prefix,str(target),"--workload",args.workload,"--output-dir",str(folder/"results"),*variant]
    if (item.module,item.number) in {("llm-inference","35"),("llm-training","32")}:
        cmd += ["--device","cpu"]
    return cmd

def execute(item,args):
    if item.mode=="unsupported":
        raise ValueError(item.note)
    expected=0 if item.mode=="cpu" else 2 if item.mode=="dual" else 1
    selection=[] if expected==0 else [int(x) for x in args.gpus.split(",")]
    selected_uuids=check_selection(query_gpus(),selection,expected) if expected else []
    root=Path(args.output).expanduser().resolve()
    root.mkdir(parents=True,exist_ok=True,mode=0o700)
    folder=root/f"{item.module}-{item.number}-{datetime.now(timezone.utc):%Y%m%dT%H%M%SZ}-{uuid.uuid4().hex[:8]}"
    folder.mkdir(mode=0o700)
    target=prepare(item,folder)
    meta={"adapter":"p102-local/v1","original_course_qualified":False,"module":item.module,"lab":item.path.stem,"mode":item.mode,
          "qualification":"not original H100/H200 course evidence","logical_scope":"cpu" if not selection else "single-host",
          "physical_gpu_indices":selection,"physical_gpu_uuids":selected_uuids,"workload":args.workload,"source_sha256":hashlib.sha256(target.read_bytes()).hexdigest(),"status":"running"}
    manifest=folder/"adapter.json"
    manifest.write_text(json.dumps(meta,indent=2)+"\n")
    try:
        command=command_for(item,target,args,folder)
        env=effective_environment(selected_uuids,item)
        if (item.module,item.number) in {("gpu-fundamentals","02"),("gpu-optimizations","10"),("llm-training","21")}:
            env["P102_DTYPE_SCOPE"]="fp32+fp16 (no Tensor Core claim)"
        if expected:
            recheck_selection(query_gpus(),selected_uuids)  # recheck same physical boards after compilation
        with (folder/"run.log").open("w") as log:
            result=subprocess.run(command, cwd=folder, env=env, stdout=log, stderr=subprocess.STDOUT, timeout=args.timeout)
        meta["returncode"]=result.returncode
        print((folder/"run.log").read_text(), end="")
        if result.returncode:
            raise subprocess.CalledProcessError(result.returncode,command)
        if item.mode.startswith("native"):
            if "p102_checks=passed" not in (folder/"run.log").read_text():
                raise ValueError("Native lab did not report its correctness checks")
        else:
            results=list((folder/"results").glob("*.json"))
            if not results:
                raise ValueError("No JSON result written")
            valid=[json.loads(p.read_text()) for p in results]
            applicable=[x for x in valid if x.get("schema")=="gpu-course-p102-result/v1" and x.get("original_course_qualified") is False and x.get("correctness")]
            if not applicable:
                raise ValueError("No distinct P102 correctness result")
            if any(v is False for x in applicable for v in x["correctness"].values()):
                raise ValueError("Adapted correctness check failed")
        meta["status"]="passed-partial" if "partial" in item.mode or item.mode=="dual" else "passed-adapted"
    except BaseException as exc:
        meta["status"]="failed"
        meta["error_type"]=type(exc).__name__
        raise
    finally:
        manifest.write_text(json.dumps(meta,indent=2)+"\n")
        print(f"P102 evidence: {manifest}")
    return 0

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    sub=parser.add_subparsers(dest="action",required=True)
    listing=sub.add_parser("list")
    listing.add_argument("--module",choices=MODULES)
    prep=sub.add_parser("prepare")
    run=sub.add_parser("run")
    for p in (prep,run):
        p.add_argument("module",choices=MODULES); p.add_argument("lab")
    prep.add_argument("destination",type=Path)
    run.add_argument("--gpus",default="1",help="Physical nvidia-smi indices, e.g. 1 or 0,1; default avoids GPU0")
    run.add_argument("--python",default=sys.executable)
    run.add_argument("--cuda-home",default=os.environ.get("CUDA_HOME","/usr/local/cuda-12.9"))
    run.add_argument("--nvtx-include",help="NVTX3 header parent, defaults to toolkit or installed Nsight Systems")
    run.add_argument("--workload",choices=("small","large"),default="small")
    run.add_argument("--output",default=str(Path.home()/".local/share/nebius-p102/results"))
    run.add_argument("--timeout",type=int,default=300)
    args=parser.parse_args()
    try:
        if args.action=="list":
            for x in catalog():
                if not args.module or x.module==args.module:
                    print(f"{x.module:27} {x.path.stem:39} {x.mode:15} {x.note}")
            return 0
        item=lookup(args.module,args.lab)
        if args.action=="prepare":
            print(prepare(item,args.destination))
            return 0
        if args.timeout<1:
            raise ValueError("--timeout must be positive")
        return execute(item,args)
    except (ValueError, OSError, subprocess.SubprocessError) as error:
        print(f"ERROR: {error}",file=sys.stderr)
        return 2

if __name__=="__main__":
    raise SystemExit(main())
