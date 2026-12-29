# VidDub-SFT comparative reporting tools (prepared, no inference)

After **all ten student cases are verified**, use the isolated teacher runner and its fresh checkpoint archive. `verify_teacher_case.py` accepts only actual successful teacher receipts labeled with 48 steps, CFG 2 and BF16. It independently validates archive CRC, successful-output hashes, original paired source/audio hashes, 81 decoded frames, pixel metrics, GPU telemetry and audio alignment, then downloads the matched verified student output and receipt and checks the student hash and input identities. It creates a three-row contact sheet. D01 timing scope differs (original smoke's separately recorded inference seconds); later student case times include validation. No pixel metric is treated as validated lip-sync quality.

```sh
python verify_teacher_case.py /path/to/viddub-teacher-results.zip D01 /tmp/verified-teacher-D01
# Save the new full actual teacher batch log in that folder as batch.log; inspect paired-contact.png.
python stage_teacher_report.py /tmp/verified-teacher-D01 'actual date/time' 'actual visual observation and limitations'
```

Stage requires the preceding master report to be exactly one case behind, completed teacher sequence D01–Dxx, and actual `MODEL LOAD DONE ... steps 48 CFG 2.0`, `CASE RESULT Dxx 0` and output checksum in the batch log. Publish original `Dxx-teacher.mp4`, receipt, telemetry, case and batch logs, run_batch, summary, metrics, contact.png, paired-contact.png, README in new `viddub/Dxx-teacher/` with the four updated master documents. Do not overwrite student paths. Use a fresh exact GitHub parent and verify no existing media is altered.

Both scripts compile; negative tests confirmed that the real D05 **student** archive and metrics cannot enter the teacher report. Positive teacher validation remains untested until actual teacher inference exists. No fake teacher receipt, output, quality score or teacher timing has been generated.
