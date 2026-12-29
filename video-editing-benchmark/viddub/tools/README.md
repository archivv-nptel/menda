# Independent VidDub student benchmark verification

These tools validate a completed **original** interactive Kaggle checkpoint without loading or running any model. They independently check ZIP CRC, every successful original output SHA-256, the exact matching published source and target audio hashes, video frame count/resolution, decoded pixel differences, GPU samples and audio correlation. They make a contact sheet for manual inspection, never invent a visual score.

Requirements: Python with NumPy, SciPy and Pillow, `ffmpeg`, `ffprobe`, access to the public benchmark repository. No tokens or model weights required.

```sh
python verify_student_case.py /path/to/viddub-student-results.zip D04 ./verified-D04
# Save the actual newest Kaggle batch-resume-*.log into ./verified-D04/batch.log.
# Review ./verified-D04/contact.png and the original output; enter your observations:
python stage_student_report.py ./verified-D04 '30 December, 02:XX IST' 'Observed visual details and limitations.'
```

The staged report and four `new-*` summary documents require a successful actual receipt, exact logged result SHA, and a remote count exactly one behind. The scripts make no GitHub writes. Publish only after manual inspection and remote Git object verification, preserving all prior original media. Teacher model reports require a separately adapted tool because the step/CFG settings differ.

Verified on actual D03 archive: three cases, D03 exact SHA `f3bdc93bd29fbde3b40ab76c644e502a611ca00c4c779c0bba95ab5d9552c082`, 675.276787062 seconds, 81 differing frames, RGB MAE 1.75293618661386, both T4s 100%, zero-lag target audio correlation 0.9997082136445454. Staging with the prior two-case report produced 3/10 student, 33/90 overall; no model was rerun and no existing D03 evidence was overwritten.
