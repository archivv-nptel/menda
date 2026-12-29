# VidDub student 2-step — complete matched benchmark (10/10)

Exact official 2-step DMD BF16 CFG1 seed 0, 81 frames, 512×512, 24 fps, 3.375 s per case. Tested on dual Tesla T4s with T5/VAE GPU1, DiT/VACE/audio adapter GPU0, bounded unmasked native SDPA. The student is complete; teacher 0/10 (prepared only at this checkpoint). Original source and target are linked on each case report.

| Case | Scenario / exact text | Case seconds | Native output | RGB MAE | GPU peaks MiB |
|---|---|---:|---|---:|---|
| [D01](D01/README.md) | English clear, static: Welcome back. This is a speech test. | 720.369 | [D01-student.mp4](D01/D01-student.mp4) | 1.577805 | 9,605/11,295 |
| [D02](D02/README.md) | English fast consonants, zoom: Quick bright birds fly over blue fields. | 692.553 | [D02-student.mp4](D02/D02-student.mp4) | 2.132071 | 9,605/8,507 |
| [D03](D03/README.md) | Hindi, natural prior Phonon voice: समझाइए कि बारिश कैसे होती है। | 675.277 | [D03-student.mp4](D03/D03-student.mp4) | 1.752936 | 9,605/8,507 |
| [D04](D04/README.md) | Bengali, prior MMS voice: আমার নাম আর প্রিয় রং কী ছিল? | 679.417 | [D04-student.mp4](D04/D04-student.mp4) | 2.123868 | 9,605/8,507 |
| [D05](D05/README.md) | Spanish, prior MMS voice, mild occlusion: Explícame cómo se forma la lluvia. | 678.590 | [D05-student.mp4](D05/D05-student.mp4) | 1.580328 | 9,605/8,507 |
| [D06](D06/README.md) | French, prior MMS voice, glasses: Explique-moi comment se forme la pluie. | 681.629 | [D06-student.mp4](D06/D06-student.mp4) | 2.404071 | 9,605/8,507 |
| [D07](D07/README.md) | English pause and low lighting: Stop. Now, please continue. | 683.538 | [D07-student.mp4](D07/D07-student.mp4) | 1.271072 | 9,605/8,507 |
| [D08](D08/README.md) | English additive noise, camera pan: The test signal is clear and strong. | 679.810 | [D08-student.mp4](D08/D08-student.mp4) | 1.903504 | 9,605/8,507 |
| [D09](D09/README.md) | English multiple synthetic faces: One person should be speaking. | 681.723 | [D09-student.mp4](D09/D09-student.mp4) | 1.347753 | 9,605/8,507 |
| [D10](D10/README.md) | Silence negative control, static: (silence) | 682.692 | [D10-student.mp4](D10/D10-student.mp4) | 1.887765 | 9,605/8,507 |

D02–D10 case inference/validation wall: 6135.229 s summed, median 681.629 s, range 675.277–692.553 s; separate model reloads excluded. D01 historical first-success smoke timed 637.942 s inference alone and 720.369 s total (includes separate load/validation). Therefore D01 not included in the comparable median. Ten archive row seconds sum 6855.598 s with mixed scope; not an actual continuous runtime. 810 decoded output frames, 33.75 s native output duration.

D10 silence: source and generated decoded PCM are entirely zero; visual lower-face drift remains. D09: larger portrait mouth changes in sampled frames while inset face appears static. These are synthetic tests, not verified natural-speaker quality or SyncNet scores. No quality winner versus the teacher yet.

All ten output files independently verified against the original cumulative archive SHA-256 `4a9df08a43872abc6ac9d0ff7f11ae0d86d0ca66cd9b67ba11f5e7af78339a20` (2,257,038 bytes; archive retained privately). The next real comparison will use the exact same cases with the official 48-step CFG2 teacher.
