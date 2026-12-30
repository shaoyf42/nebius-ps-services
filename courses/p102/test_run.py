import pathlib
import tempfile
import unittest

import run

class P102Tests(unittest.TestCase):
    def test_catalog_accounts_for_all_original_labs(self):
        items=run.catalog()
        self.assertEqual(len(items),110)
        self.assertEqual(run.lookup("custom-cuda-kernels","01").mode,"native")
        self.assertEqual(run.lookup("custom-cuda-kernels","10").mode,"unsupported")
        self.assertEqual(run.lookup("llm-inference","35").mode,"cpu")
        self.assertEqual(run.lookup("advanced-gpu-communication","08").mode,"dual")
        self.assertEqual(run.lookup("llm-inference","10").mode,"unsupported")

    def test_native_prepare_preserves_original_source(self):
        item=run.lookup("custom-cuda-kernels","01")
        original=item.path.read_bytes()
        with tempfile.TemporaryDirectory() as temp:
            target=run.prepare(item,pathlib.Path(temp))
            self.assertIn("P102-100", (target.parent/"common.cuh").read_text())
            self.assertIn("p102_checks=passed",target.read_text())
            self.assertNotIn("gpu-course-result/v1",(target.parent/"common.cuh").read_text())
        self.assertEqual(item.path.read_bytes(),original)

    def test_python_prepare_separates_evidence(self):
        item=run.lookup("llm-training","01")
        original=item.path.read_bytes()
        with tempfile.TemporaryDirectory() as temp:
            target=run.prepare(item,pathlib.Path(temp))
            self.assertNotIn("torch.bfloat16", target.read_text())
            self.assertIn("enabled=False",target.read_text())
            self.assertIn("gpu-course-p102-result/v1",(target.parent/"course_evidence.py").read_text())
            self.assertIn("compute_capability", (target.parent/"common.py").read_text())
        self.assertEqual(item.path.read_bytes(),original)

    def test_unsupported_not_prepared(self):
        with tempfile.TemporaryDirectory() as temp:
            with self.assertRaises(ValueError):
                run.prepare(run.lookup("custom-cuda-kernels","10"),pathlib.Path(temp))

    def test_gpu_selection_rejects_busy_wrong_and_duplicate(self):
        rows={0:("NVIDIA P102-100",10100,4400,"GPU-11111111-1111-1111-1111-111111111111"),1:("NVIDIA P102-100",10100,10000,"GPU-22222222-2222-2222-2222-222222222222"),2:("NVIDIA H100",80000,79000,"GPU-33333333-3333-3333-3333-333333333333")}
        run.check_selection(rows,[1],1)
        for selection,count in [([0],1),([2],1),([1,1],2),([1],2),([3],1)]:
            with self.assertRaises(ValueError):
                run.check_selection(rows,selection,count)

    def test_reject_bare_cuda_index(self):
        with self.assertRaises(ValueError):
            run.effective_environment([1])

    def test_board_selection_survives_reordered_nvml_indices(self):
        a="GPU-11111111-1111-1111-1111-111111111111"
        b="GPU-22222222-2222-2222-2222-222222222222"
        rows={0:("NVIDIA P102-100",10240,4400,a),1:("NVIDIA P102-100",10240,10000,b)}
        uuids=run.check_selection(rows,[1],1)
        self.assertEqual(uuids,[b])
        swapped={0:rows[1],1:rows[0]}
        run.recheck_selection(swapped,uuids)
        env=run.effective_environment(uuids)
        self.assertEqual(env["CUDA_VISIBLE_DEVICES"],b)
        self.assertEqual(env["P102_PHYSICAL_GPU"],b)
        for bad in ({1:rows[0]}, {0:("NVIDIA P102-100",10240,4400,b),1:rows[0]}, {0:rows[1],1:rows[1]}):
            with self.assertRaises(ValueError):
                run.recheck_selection(bad,uuids)

    def test_dual_uuid_mask_preserves_selection_order(self):
        a="GPU-11111111-1111-1111-1111-111111111111"
        b="GPU-22222222-2222-2222-2222-222222222222"
        rows={0:("NVIDIA P102-100",10240,10000,a),1:("NVIDIA P102-100",10240,10000,b)}
        uuids=run.check_selection(rows,[1,0],2)
        self.assertEqual(uuids,[b,a])
        run.recheck_selection({0:rows[1],1:rows[0]},uuids)
        self.assertEqual(run.effective_environment(uuids)["CUDA_VISIBLE_DEVICES"],b+","+a)

    def test_nvtx_older_toolkit_fallback(self):
        with tempfile.TemporaryDirectory() as temp:
            older=pathlib.Path(temp)/"nvtx"
            (older/"nvtx3").mkdir(parents=True)
            (older/"nvtx3"/"nvToolsExt.h").touch()
            self.assertEqual(run.find_nvtx([pathlib.Path(temp)/"missing",older]),older)

    def test_grpo_preserves_config_keyword(self):
        with tempfile.TemporaryDirectory() as temp:
            target=run.prepare(run.lookup("llm-training","07"),pathlib.Path(temp))
            self.assertIn("bf16=False",target.read_text())
            self.assertNotIn("fp32=False",target.read_text())

    def test_partial_precision_and_cutlass_scope_are_truthful(self):
        with tempfile.TemporaryDirectory() as temp:
            target=run.prepare(run.lookup("llm-training","21"),pathlib.Path(temp))
            self.assertNotIn("torch.bfloat16",target.read_text())
            self.assertNotIn("bf16_and_fp16",target.read_text())
        with tempfile.TemporaryDirectory() as temp:
            target=run.prepare(run.lookup("custom-cuda-kernels","09"),pathlib.Path(temp))
            self.assertIn("cutlass_fused_correctness=not_run",target.read_text())

    def test_cmp_profiler_lab_is_not_runnable(self):
        item=run.lookup("gpu-fundamentals","08")
        self.assertEqual(item.mode,"unsupported")
        self.assertIn("CUPTI",item.note)

    def test_kv_capacity_uses_actual_fp32_element_size(self):
        with tempfile.TemporaryDirectory() as temp:
            s=run.prepare(run.lookup("llm-inference","26"),pathlib.Path(temp)).read_text()
            self.assertIn('dtype_bytes = probe.element_size()',s)
            self.assertIn('kv_bytes_per_token(32, kv_heads, 128, dtype_bytes)',s)
            self.assertIn('"dtype_bytes": dtype_bytes',s)
            self.assertIn('kv_bytes_per_token(32, 8, 128, dtype_bytes)',s)
            self.assertIn('dtype=torch.float32',s)

    def test_checkpoint_requires_scoped_cublas_workspace(self):
        item=run.lookup("llm-training","24")
        board="GPU-22222222-2222-2222-2222-222222222222"
        env=run.effective_environment([board],item)
        self.assertEqual(env.get("CUBLAS_WORKSPACE_CONFIG"),":4096:8")
        self.assertEqual(env["CUDA_VISIBLE_DEVICES"],board)

    def test_pure_cpu_mechanisms_need_no_torch_runtime(self):
        for number in ("27","28"):
            with tempfile.TemporaryDirectory() as temp:
                target=run.prepare(run.lookup("llm-inference",number),pathlib.Path(temp))
                self.assertNotIn("torch = load_torch()",target.read_text())
                self.assertIn('"device": "cpu"',target.read_text())

if __name__=="__main__":
    unittest.main()
