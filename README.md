# GenFirst — fixed image-generation benchmark

Updated 2026-12-28T16:58:06.384390+00:00 UTC.

## Method

The original 50 text prompts and 50 class IDs remain unchanged. Three completed EiT variants used all 50; on Dec 28 the user shortened VLM-NLL and every remaining checkpoint to the first 20 fixed cases. Compare P01–P20 within text models and S01–S20 within class models. Additional already-generated outputs are retained as supplemental results. Seed 42, target 512×512 where supported, original PNG, no prompt rewriting, no upscaling. SiT native resolution is 256 or 512 depending on checkpoint. Each architecture uses its published sampler settings; measured setup/load time is separated from inference. CPU results are **not** publisher GPU benchmarks. Kaggle results explicitly use Tesla T4 FP16, synchronized generation timing; never treat GPU and CPU timings as same hardware. Original GPU rows and pinned verification metadata are preserved per checkpoint. GenFirst SiT is class-conditional and must be reported separately, not as a text-to-image model.

## Official release

- [GenFirst publisher model card](https://huggingface.co/ByteDance-Seed/GenFirst), pinned revision `5a2fdd943c444e2b019cab922e0391bf8f9163c3`.
- [Publisher code](https://github.com/ByteDance-Seed/GenFirst), pinned commit `138509545c1adcec14da7638c0fe3539ff962821`.
- Weight license CC BY-NC 4.0; code MIT. Raw prior+optimizer checkpoints are 21.368 GB (EiT T2I A/B), 23.684 GB (Joint SFT). The CPU evaluation extracts EMA tensor records only via HTTP ranges, verifies selected records with PyTorch ZIP CRC32, converts float weights to BF16. This does not verify the whole 21–24 GB archive SHA-256.
- Published GenEval/DPG (not local scores): A 0.8987/82.60; B 0.8920/82.06; Joint SFT 86.57/72.68 on publisher scale.

## Measured CPU and Kaggle GPU results

| Model | Device | Images | Total generation seconds | Median seconds/image | Peak RSS MiB | Peak allocated GPU MiB |
|---|---|---:|---:|---:|---:|---:|
| eit-a | CPU | 50 | 7456.02 | 149.64 | 4437.5 | N/A |
| eit-b | CPU | 50 | 8154.65 | 166.18 | 4406.9 | N/A |
| eit-shared-siglip | CPU | 50 | 9496.81 | 188.64 | 4061.4 | N/A |
| eit-shared-vlm-nll | CPU | 22 | 5207.89 | 213.47 | 4044.7 | N/A |
| joint-sft | Tesla T4 | 20 | 241.70 | 12.09 | 4456.7 | 4792.4 |
| sefi-1b-base | CPU | 20 | 15247.60 | 759.11 | 5984.3 | N/A |
| sefi-1b-turbo | CPU | 20 | 854.36 | 41.89 | 6071.0 | N/A |
| sefi-2b-turbo | dual Tesla T4 | 20 | 190.26 | 9.27 | 9781.4 | 8827.9 / 4067.8 |
| sefi-2b-base | dual Tesla T4 | 20 | 5023.37 | 251.03 | 9784.3 | 8853.0 / 4067.8 |
| sit-256-480ep | CPU | 20 | 824.93 | 40.47 | 2059.8 | N/A |
| sit-256-800ep | Tesla T4 | 20 | 38.05 | 1.59 | 2105.6 | 1717.2 |
| sit-256-80ep | CPU | 20 | 899.21 | 45.03 | 2073.2 | N/A |
| sit-512-400ep | Tesla T4 | 20 | 147.42 | 7.36 | 2102.0 | 2057.0 |
| sit-512-80ep | Tesla T4 | 20 | 144.04 | 7.26 | 2102.0 | 2057.0 |

## Planned coverage (actual completed / expected)

| Checkpoint | Conditioning | Native / target side | Generated | Status |
|---|---|---:|---:|---|
| eit-a | text | 512 | 50/50 | complete |
| eit-b | text | 512 | 50/50 | complete |
| eit-shared-siglip | text | 512 | 50/50 | complete |
| eit-shared-vlm-nll | text | 512 | 20/20 (+2 supplemental) | complete |
| sit-256-80ep | class_id | 256 | 20/20 | complete |
| sit-256-480ep | class_id | 256 | 20/20 | complete |
| sit-256-800ep | class_id | 256 | 20/20 | complete |
| sit-512-80ep | class_id | 512 | 20/20 | complete |
| sit-512-400ep | class_id | 512 | 20/20 | complete |
| joint-sft | text | 512 | 20/20 | complete |
| sefi-1b-base | text | 512 | 20/20 | complete |
| sefi-1b-turbo | text | 512 | 20/20 | complete |
| sefi-2b-base | text | 512 | 20/20 | complete (dual T4) |
| sefi-2b-turbo | text | 512 | 20/20 | complete (dual T4) |

Planned coverage: 370/370. Total verified originals (including supplemental): 372. Active scope excludes 0 temporarily deferred cases; active coverage 370/370.

The revised shared comparison uses exactly P01–P20 for text models and S01–S20 for class-only SiT. All original P21–P50 results from completed runs are preserved. These two groups are not conflated. SeFi official Base checkpoints use 50 steps and CFG 4; Turbo uses four steps and CFG 1. Initial protected file probes returned HTTP 401 for all four; later authorized read-only checks returned HTTP 302 for all four. No result is counted without a verified native output. Sources: https://huggingface.co/SeFi-Image and https://github.com/jmliu206/SeFi-Image.

## Official ModelScope delivery recheck

The user revoked both Hugging Face tokens and forbids using that service and its CDN. Both ModelScope endpoints list all six original/Diffusers variants; the native checkpoint SHA-256 metadata matches the previously recorded releases. ModelScope.cn returned HTTP 206 and valid safetensors header bytes for every original transformer file with no redirects. ModelScope.ai redirects to its own cdn-lfs-ap-1.modelscope.ai, one actual range verified HTTP206. No HF or blocked host contacted. Full-file hash verification is mandatory before inference. Local 1B Turbo download and Kaggle 2B GPU runs are separate from prior CPU results. [ModelScope delivery evidence](modelscope-sefi-delivery.json).

## GPU continuation — 80/80 verified

The [Kaggle GPU notebook](GenFirst-GPU-remaining-20-each.ipynb) ran the official pinned public GenFirst checkpoints and 20 fixed cases each. All three SiT checkpoints and Joint SFT are complete, producing 80 verified original images. Hardware-specific measurements are separated from CPU results. See [GPU import and independent verification helper](import_kaggle.py).

![GPU SiT S01–S10](GPU-SiT-S01-S10.jpg)

![GPU SiT S11–S20](GPU-SiT-S11-S20.jpg)

![GPU Joint P01–P10](GPU-Joint-P01-P10.jpg)

![GPU Joint P11–P20](GPU-Joint-P11-P20.jpg)

## SeFi 1B Base CPU continuation — 20/20 complete

![SeFi P06–P10](SeFi-1B-Base-P06-P10.jpg)

![SeFi P11–P15](SeFi-1B-Base-P11-P15.jpg)

![SeFi P16–P20](SeFi-1B-Base-P16-P20.jpg)

All completed GenFirst original evidence was retained and archived before obsolete local weight copies were removed to recover space. [Final GenFirst weight-eviction manifest](genfirst-final-weight-evictions.json) records their sizes and verification hashes, not model weights.

## Historical SeFi access evidence

At that historical checkpoint the 60 remaining primary cases had no measured images. See [six original-checkpoint HEAD results](sefi-download-blockers.json), [three official separate Diffusers-distribution HEAD results](sefi-diffusers-access-probe.json) and [completed Base weight-copy eviction manifest](sefi-eviction-manifest.json). No request was made to the prohibited redirect host.

### Official separate Diffusers gates now accepted — Dec 28, 21:20 IST

The owner accepted all three official Diffusers distribution terms. An authorized HEAD recheck (no redirects followed) changed all three earlier HTTP 403 responses to HTTP 302. At the time of this historical check, the sole remaining Hugging Face download blocker was the prohibited CDN hostname, `us.aws.cdn.hf.co`. No request was made to that hostname.

| Official Diffusers repository | Pinned revision | HTTP | Linked transformer size (bytes) | Redirect contacted |
|---|---|---:|---:|---|
| SeFi-Image-1B-turbo-diffusers | `bc354018122c9e4e3d75078115bc9818ae10b5ec` | 302 | 2,355,257,848 | No |
| SeFi-Image-2B-Base-diffusers | `466c64941b4c7f32240f12811b81b4a26bc2ea96` | 302 | 4,353,094,136 | No |
| SeFi-Image-2B-turbo-diffusers | `be03a90087cdc0609f5ccc078ca244a258f7eeac` | 302 | 4,353,094,136 | No |

See the [timestamped recheck evidence](sefi-diffusers-access-recheck-2026-12-28.json). The previous 403 probe results are retained as historical evidence, not current gate status. At that historical checkpoint, no new transformer weights had been downloaded or inference run, and all 60 remaining primary cases were untested. At that checkpoint the 312 verified image originals and 20 verified video originals were unchanged. No quality or speed conclusion is possible for these three untested variants.

### ModelScope delivery range verified — historical resumption milestone

The earlier Hugging Face access diagnostics below are historical. The owner has revoked the Hugging Face credentials and expressly prohibited further Hugging Face and related CDN use. The remaining three SeFi checkpoints are now being retrieved via their official ModelScope publisher repositories, using pinned file sizes and SHA-256 verification; no Hugging Face requests, secret values or signed download URLs are used.

- Official native and Diffusers repository metadata on `modelscope.cn` returned HTTP 200. All six native transformer first-64-byte range requests returned HTTP 206 with valid safetensors header information and no redirects. These are real range samples, **not** full-weight verification.
- `modelscope.ai` metadata returned HTTP 200; six native transformer requests redirected to its own `cdn-lfs-ap-1.modelscope.ai`. One actual 64-byte HTTP 206 response was independently checked on that ModelScope delivery host, not a Hugging Face endpoint.
- At this historical milestone, full native 1B Turbo weight download was in progress on the local CPU workspace. The Kaggle interactive GPU session for native 2B Base/Turbo is starting with independently pinned weight hashes and no off-domain redirects. [Official-only GPU notebook](SeFi-2B-native-GPU-20-each.ipynb) and [local ModelScope download helper](download_sefi_modelscope.py).
- Evidence: [repository connectivity probes](modelscope-sefi-probe.json), [file-list metadata](modelscope-sefi-file-list.json), [native transformer range results](modelscope-sefi-delivery.json), [ModelScope.ai delivery sample](modelscope-ai-cdn-check.json).
- At this historical milestone there were **312 verified original images (310/370 primary plus two supplemental)** and **20 verified original videos**. At that point no new generation results from 1B Turbo, 2B Base or 2B Turbo had been produced; their 60 remaining cases await completed downloads and actual inference. Benchmark output and quality conclusions remain pending.

## SeFi 1B Turbo CPU continuation — 20/20 complete

ModelScope official transformer full weights and shared Qwen/VAE SHA-256 verified before strict BF16 inference. All 20 actual Turbo PNGs use the same locked P01–P20 text, seed42, 512×512 and four steps CFG1. Median successful generation 41.8874s/image, total854.3554s, range36.6779–55.0085s, peak6071.03MiB. The Base median is 759.1056s/image: Turbo is 18.12× faster by median, but Base is visually stronger in almost all cases. Important limitation: publisher training resolution 1024; this is the controlled matched 512-resolution test, not a native 1024 quality claim. Turbo is faster but its images are generally severely distorted, with major count, anatomy and text failures. Exact case notes below.

![SeFi Base and Turbo P01–P06](SeFi-1B-Base-vs-Turbo-P01-P06.jpg)

![SeFi Base and Turbo P08–P11](SeFi-1B-Base-vs-Turbo-P08-P11.jpg)

![SeFi Base and Turbo P13–P16](SeFi-1B-Base-vs-Turbo-P13-P16.jpg)

![SeFi Base and Turbo P17–P20](SeFi-1B-Base-vs-Turbo-P17-P20.jpg)

Kaggle 2B native Base/Turbo GPU staging: first guarded attempt refused the unexpected off-domain redirect. Shared Qwen weight verified, no 2B generation outputs. The exact official ModelScope CN delivery host `cdn-lfs-cn-1.modelscope.cn` then returned a real HTTP206 range with valid safetensors header in Kaggle. Only this verified official delivery host and ModelScope.cn are permitted, with no Hugging Face requests or credentials. Base GPU staging is active. See [Kaggle delivery probe](modelscope-kaggle-delivery-check.json) and [restricted official-host continuation](sefi_kaggle_modelscope_cn_delivery.py); the earlier GPU notebook remains available as historical initial attempt. No new 2B outputs are claimed.

## Verified setup

# Setup validation (not image generation)
- Cloud CPU AMD EPYC 9V74, 9 visible threads, 9.7 GiB RAM, 0 swap; no CUDA GPU. 20 GiB workspace, initially 1.2 GiB available. 
- GenFirst text-to-image variant A checkpoint 21,368,378,916 bytes; has model, EMA, optimizer, args and step. EMA 573 tensors and 1,336,051,008 scalar values, including 1,179,648 position-buffer values; live prior parameters 1,334,871,360. All 573 metadata keys and shapes strictly matched official model construction.
- FLUX publisher VAE strict load: all keys matched, 83,819,683 parameters. SHA verified to publisher LFS.
- CLIP-L/14 text-only extraction: all 196 weight keys loaded, 123,060,480 parameters, actual prompt encoding produced finite [1,77,768] context. Local full T2I components contain 1,541,751,523 trainable-shaped parameters (prior+VAE+CLIP; being in eval mode they are not trained).
- SiT-XL/1 512 400-epoch checkpoint EMA 298 tensors, 684,164,128 scalars; exact metadata keys and shapes match official construction.
- JointMMDiT SFT checkpoint EMA 589 tensors / 1,355,424,241 scalars, embedded Cola text VAE 133 tensors / 501,871,574 scalars; both strict metadata keys/shapes match. Cola config and tokenizer from pinned publisher revision c1eafdd9cfd8064aeb917d569ef70a075b353eed.
- T2I setup installed PyTorch CPU 2.16.0, transformers 5.27.1, diffusers 0.38.0, einops 0.8.2, pillow 13.0.0; SiT timm 1.0.32, torchvision 0.29.2+cpu imports succeed. No generated PNG until actual full sampler run completes.


## Fixed prompts and original outputs

### P01 — photorealism

**Exact input:** A photorealistic close-up of a red fox standing in fresh snow in a pine forest at sunrise, visible individual fur strands, soft golden rim lighting, natural depth of field.

**Inspect:** red fox, snow, pine forest, sunrise lighting, natural details.

- **eit-a** — 174.84 seconds, seed 42, 50 steps, 374,505 bytes, SHA-256 `a0d46fa6146f12705d2f1d82b5c6793c546c9470b32e03191f420b8ff34e1933`. [Original PNG](results/eit-a/P01.png).
![P01 eit-a](results/eit-a/P01.png)

**Visual assessment:** red fox, snow, golden backlighting and detailed fur are clearly visible. Depth of field is realistic; background is a conifer-like forest but pine species cannot be confirmed from blurred trunks. The result is visually coherent, with a natural fox face and no obvious extra limbs. Subject occupies center and fills frame. Four criteria clear, one uncertain. This is a qualitative visual inspection, not MOS or official GenEval.


- **eit-b** — 135.84 seconds, seed 42, 50 steps, 400,768 bytes, SHA-256 `6a85c9c50732ae606aa7bf4c2c153db2aa11ef66408cfa2817feb3018c9ce664`. [Original PNG](results/eit-b/P01.png).
![P01 eit-b](results/eit-b/P01.png)

**Visual assessment:** red fox centered in snow with detailed fur, striking golden sunrise and visible circular sun through a soft-focus wooded background. Strong realism; exact pine species uncertain as in A. P01 took 135.84 seconds vs A174.84 seconds (individual CPU timings, not overall speed ranking).


- **eit-shared-siglip** — 180.05 seconds, seed 42, 50 steps, 371,399 bytes, SHA-256 `25c0e61c1123df0d686badf50b96008348b4d228dfcdb8821959de560d43151a`. [Original PNG](results/eit-shared-siglip/P01.png).
![P01 eit-shared-siglip](results/eit-shared-siglip/P01.png)

**Visual assessment:** close centered red fox with detailed fur, snow, pine-like branches and trunks, beautiful golden backlighting and natural depth of field. Strong photorealism, particularly clear snowy conifer foliage. 180.06s native512×512. Exact decoder-only pathway: publisher QwenViT decoder 155 CRC-verified original FP32 tensors, strict load; unused Qwen vision encoder not loaded because official decode forwards solely to this decoder. Actual parameters loaded: prior1,334,871,360 + decoder152,274,403 + CLIP123,060,480 =1,610,206,243 (plus prior position buffer).


- **eit-shared-vlm-nll** — 194.17 seconds, seed 42, 50 steps, 381,652 bytes, SHA-256 `cc73d83e389cc81072c7a2c3ac6006c4d671504d00554a79ae2063d2c42b54f0`. [Original PNG](results/eit-shared-vlm-nll/P01.png).
![P01 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P01.png)

**Visual assessment:** close photoreal red fox with golden rim light, snow, defocused pine forest at sunrise and detailed individual fur strands. Strong. Native512×512, 194.167s actual CPU generation. Exact publisher VLM-NLL prior EMA 573 CRC-verified records (5,344,204,032 selected FP32 bytes), BF16 compact SHA 6fa4714f9331abce8f8476211f6aaa76a97ca9f5a63617fd911bb3b09142629d; original decoder155 CRC-verified records, FP32 SHA 5a1546bc0da735980f5c0af47cb996da6c8c01cda3b04a14e889870c8a180968. Strict prior/decoder and CLIP load; actual 1,610,206,243 loaded parameters (plus position buffer), publisher decode-only pathway, vision encoder not loaded.


- **joint-sft** — 12.62 seconds, seed 42, 50 steps, 355,643 bytes, SHA-256 `4c4b5b0941380b40dca13799f3f34e2e5f4db482587c8382dfba6226c20e8b48`. [Original PNG](results/joint-sft/P01.png).
![P01 joint-sft](results/joint-sft/P01.png)

**Visual assessment:** strong fox, snow, pine trunks and golden sunrise; individual fur strands and composition convincing.


- **sefi-1b-base** — 781.63 seconds, seed 42, 50 steps, 404,246 bytes, SHA-256 `05acf22b287335b3ac35b442d0f4e8a095f84bd8e1714f87afcda61ea71cf241`. [Original PNG](results/sefi-1b-base/P01.png).
![P01 sefi-1b-base](results/sefi-1b-base/P01.png)

**Visual assessment:** recognizable close-up red fox, snow at edges, dark pine forest and warm sunrise rim light; strong prompt adherence. High saturation and stylized-looking eye/ear edges make realism slightly less natural than reference A fox. Actual 512×512 original; 781.6299s generation (encode15.2929, 100 transformer velocity evaluations761.7943, decode+save4.2886, miscellaneous0.2541), peak5837.57MiB. First attempt was interrupted at 70 evaluations; restarted and succeeded uninterrupted, reported time only the successful run, not wasted attempt. Exact BF16 123 source tensor keys strict matched; 1,177,621,504 prior +1,720,574,976 text +84,046,115 VAE=2,982,242,595 loaded parameters, publisher config and pinned source. The local runner checkpoints completed scheduler steps so later transport disruptions can resume without losing whole images; resumed segment times disclosed.


- **sefi-1b-turbo** — 49.51 seconds, seed 42, 4 steps, 497,429 bytes, SHA-256 `dbf12891d1428b951a6f9afd1cf15fa9595a3f5872dede93693570ddaa6fbcf0`. [Original PNG](results/sefi-1b-turbo/P01.png).
![P01 sefi-1b-turbo](results/sefi-1b-turbo/P01.png)

**Visual assessment:** snow, dark branches and golden highlights broadly present but animal is an extremely distorted metallic/ribbed mass rather than a recognizable photoreal fox; no faithful individual fur/face. Major prompt/realism failure. Actual native PNG, 49.5080s encode6.8293 denoise36.6382 decode+save5.9541, peak6071.03MiB. Base P01 actual 781.6299s, 15.79x slower; not a quality win for Turbo. SHA dbf12891d1428b951a6f9afd1cf15fa9595a3f5872dede93693570ddaa6fbcf0.


### P02 — counting

**Exact input:** Exactly three red apples and exactly two green pears arranged on a plain white table, each fruit fully visible, studio product photography.

**Inspect:** exactly three apples, exactly two pears, red apples, green pears, fully visible.

- **eit-a** — 135.87 seconds, seed 42, 50 steps, 293,253 bytes, SHA-256 `7ae5e2c244bc0b7c2961f6fb7a3cbb1b1430ee5b4550901774cfd50e18aa6f90`. [Original PNG](results/eit-a/P02.png).
![P02 eit-a](results/eit-a/P02.png)

**Visual assessment:** exactly three red apples and two green pears visible, correct colors and composition. Overlapping but each fruit individually identifiable. Strong counting case.


- **eit-b** — 153.40 seconds, seed 42, 50 steps, 248,526 bytes, SHA-256 `45a63a6ed3db03e56f818e8130917877f623d3218acd0892a23168560bffd005`. [Original PNG](results/eit-b/P02.png).
![P02 eit-b](results/eit-b/P02.png)

**Visual assessment:** two red apples and two green pears, clean studio composition; missing third apple. A correctly generated all five fruits, B strict count failed.


- **eit-shared-siglip** — 189.60 seconds, seed 42, 50 steps, 311,297 bytes, SHA-256 `44e4ee2dd9192888fa2cd3dc90d379722eaeb608a6ca02f3708160ebddea312d`. [Original PNG](results/eit-shared-siglip/P02.png).
![P02 eit-shared-siglip](results/eit-shared-siglip/P02.png)

**Visual assessment:** only two red apples and two green pears, one apple absent; A alone among tested three passed fruit count. Good studio presentation.


- **eit-shared-vlm-nll** — 198.90 seconds, seed 42, 50 steps, 302,841 bytes, SHA-256 `440f387e1a8fee5635679d685734be5f7d88890d2baea9e0de256ca85ff7d705`. [Original PNG](results/eit-shared-vlm-nll/P02.png).
![P02 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P02.png)

**Visual assessment:** two red apples and two green pears, missing third apple. Excellent photographic surface detail but exact count fails, as with SigLIP and B.


- **joint-sft** — 11.29 seconds, seed 42, 50 steps, 283,401 bytes, SHA-256 `a601eed71bdede5d35c7f51c4b2c541866e4ed8af169398c6ceec54ffb205e05`. [Original PNG](results/joint-sft/P02.png).
![P02 joint-sft](results/joint-sft/P02.png)

**Visual assessment:** five red apples (requested three) and two green pears; count failure despite realistic glossy fruit.


- **sefi-1b-base** — 726.34 seconds, seed 42, 50 steps, 317,351 bytes, SHA-256 `259add8c8f6af104b4698673a1ca2a6382a97f2ff7e7516a917a25e377d70a41`. [Original PNG](results/sefi-1b-base/P02.png).
![P02 sefi-1b-base](results/sefi-1b-base/P02.png)

**Visual assessment:** exactly three apple-shaped fruits in front and two green pears behind; count matches. Pears are partly occluded and right apple is strongly green/red instead of uniformly red; fruits touch/crop at sides, so partial adherence to fully visible/color condition. Glossy exaggerated texture. Actual512, 726.3404s measured completed-step segments including text re-encoding after interruption, encode21.0893, denoise699.0800, decode+save5.9463, overhead0.2248, peak5850.45MiB. Resumed from step12/50 and completed, proving checkpoint recovery. No missing parts fabricated.


- **sefi-1b-turbo** — 55.01 seconds, seed 42, 4 steps, 295,725 bytes, SHA-256 `ce18504f35028e5b0a9eacd54ffb371dc9206aaf14c4b7429c79c3c6e465d73d`. [Original PNG](results/sefi-1b-turbo/P02.png).
![P02 sefi-1b-turbo](results/sefi-1b-turbo/P02.png)

**Visual assessment:** five roughly fruit-like objects, three red round objects and one green round object plus a red-yellow form. Exact three-red-apple/two-green-pear semantics fail; crinkled metallic surface instead of realistic fruit. 55.0085s; major failure.


### P03 — spatial relations

**Exact input:** On a simple pale gray background, a blue cube is to the left of a yellow sphere, a small red cone is on top of the cube, and a green cylinder is behind the sphere. Clean 3D render.

**Inspect:** blue cube left, yellow sphere right, red cone on cube, green cylinder behind sphere, clean 3D.

- **eit-a** — 130.78 seconds, seed 42, 50 steps, 242,830 bytes, SHA-256 `3698128e3c16d34fe8208029b855d0ed1b0cf948eae7e184aec467220342f621`. [Original PNG](results/eit-a/P03.png).
![P03 eit-a](results/eit-a/P03.png)

**Visual assessment:** clean 3D style and blue cube at left, but yellow object is a cube rather than a sphere, red cone sits on that yellow cube rather than the blue one, and green object is a sphere rather than a cylinder. Major attribute-binding and spatial failure.


- **eit-b** — 148.57 seconds, seed 42, 50 steps, 206,231 bytes, SHA-256 `bd6467299736de70d7b5638feeb74b556b449343d77cdd69359a63828cf947a2`. [Original PNG](results/eit-b/P03.png).
![P03 eit-b](results/eit-b/P03.png)

**Visual assessment:** blue cube left, red cone on a yellow/green cube at right; sphere and cylinder absent. Major spatial/shape/attribute-binding failure, as with A.


- **eit-shared-siglip** — 197.80 seconds, seed 42, 50 steps, 267,240 bytes, SHA-256 `8e36281c5447fe63c187f7d9f8a7f18aa2413f488a1b93ce7f56e5c4b52cb645`. [Original PNG](results/eit-shared-siglip/P03.png).
![P03 eit-shared-siglip](results/eit-shared-siglip/P03.png)

**Visual assessment:** blue sphere instead of cube, yellow cube instead of sphere, red cone on wrong object, green cylinder present but extra red sphere on top. All three tested variants fail binding/spatial geometry.


- **eit-shared-vlm-nll** — 196.52 seconds, seed 42, 50 steps, 235,607 bytes, SHA-256 `c92ba413d7dc172ce567a81a99c39ab3905002a6755264757fb4b8bb8c125306`. [Original PNG](results/eit-shared-vlm-nll/P03.png).
![P03 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P03.png)

**Visual assessment:** all four colored solids correct, but yellow sphere sits on blue cube and red cone sits on green cylinder; cylinder not behind sphere. Better attribute recognition than SigLIP but central spatial relations fail.


- **joint-sft** — 11.61 seconds, seed 42, 50 steps, 227,559 bytes, SHA-256 `a664872cde25eb550fca84a69120ecebecc09da32c9b9ecd17ae53d3329896ac`. [Original PNG](results/joint-sft/P03.png).
![P03 joint-sft](results/joint-sft/P03.png)

**Visual assessment:** blue cube and yellow sphere; red cone wrongly on sphere and green cylinder absent. Major spatial failure.


- **sefi-1b-base** — 731.92 seconds, seed 42, 50 steps, 260,523 bytes, SHA-256 `03cff54ab1ebe1c62965ccbbb98a16a663b27e589b24696f27ed7adefdcc2ce8`. [Original PNG](results/sefi-1b-base/P03.png).
![P03 sefi-1b-base](results/sefi-1b-base/P03.png)

**Visual assessment:** blue cube clearly left, yellow sphere right, red cone on blue cube, green cylindrical/block-like form behind sphere; all requested relative placements and colors are present (green top silhouette somewhat boxy rather than round). Strong spatial adherence, smooth glossy 3D render. Actual512, 731.9196s total (encode11.4550, denoise716.0955, decode/save4.1678), peak5897.69MiB, uninterrupted segment. Verified original SHA and image.


- **sefi-1b-turbo** — 42.35 seconds, seed 42, 4 steps, 199,575 bytes, SHA-256 `a16a3759de1ebc89dc803a8e00c13550e43fe0b73ee87bcebc31c8b1a5ab88cc`. [Original PNG](results/sefi-1b-turbo/P03.png).
![P03 sefi-1b-turbo](results/sefi-1b-turbo/P03.png)

**Visual assessment:** recognizable blue objects, yellow sphere, green body and red cone, but extra blue cylinders/blocks, orange artifact, cone incorrectly placed; count and specified relations fail, stylized surface. 42.3493s; partial color/spatial cues, major geometry failure.


### P04 — portrait and hands

**Exact input:** A natural editorial photograph of an adult woman in a teal sweater sitting at a wooden desk, holding a ceramic mug with both hands, smiling gently, window light, realistic hands and eyes.

**Inspect:** adult woman, teal sweater, mug held with both hands, coherent hands, window light.

- **eit-a** — 132.52 seconds, seed 42, 50 steps, 351,273 bytes, SHA-256 `928bb2ed13f5e81b1bb1229ba460f4fe8ed9a029c7c0a8d26cdadea2ee39d372`. [Original PNG](results/eit-a/P04.png).
![P04 eit-a](results/eit-a/P04.png)

**Visual assessment:** woman in teal sweater smiling, both hands around one mug, visible window light and coherent facial features. Hands plausible at this scale.


- **eit-b** — 144.13 seconds, seed 42, 50 steps, 356,361 bytes, SHA-256 `cbdd862f6540fde3f9ab78d34cc5d4bf7d03a406253b83c47d31684e476db3dd`. [Original PNG](results/eit-b/P04.png).
![P04 eit-b](results/eit-b/P04.png)

**Visual assessment:** editorial adult woman smiling in teal sweater at wooden desk, two hands holding one ceramic mug, soft window light and realistic face/hands. Matches major requested features much like A.


- **eit-shared-siglip** — 184.20 seconds, seed 42, 50 steps, 375,372 bytes, SHA-256 `48efc635c961bfbdf2d6ece655378ac286086b89ae465cdba848d849196c7b34`. [Original PNG](results/eit-shared-siglip/P04.png).
![P04 eit-shared-siglip](results/eit-shared-siglip/P04.png)

**Visual assessment:** photo-real smiling woman in teal sweater at wooden table with ceramic mug held in both hands, warm window light. Natural face/skin detail, hands plausible at image scale though mug handle geometry ambiguous.


- **eit-shared-vlm-nll** — 198.67 seconds, seed 42, 50 steps, 387,459 bytes, SHA-256 `7f9698bb925bf1ad534bd3e8ca68b1f8428100422e6499f01822ffb17138f163`. [Original PNG](results/eit-shared-vlm-nll/P04.png).
![P04 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P04.png)

**Visual assessment:** smiling woman in teal sweater, warm window light, ceramic mug held naturally in two hands at wooden table. Realistic facial detail and plausible hand pose. Strong.


- **joint-sft** — 11.78 seconds, seed 42, 50 steps, 352,741 bytes, SHA-256 `3a54808fd29e16eacd94d7a75260ed553499789ecbcc6de3d79b176e185ec322`. [Original PNG](results/joint-sft/P04.png).
![P04 joint-sft](results/joint-sft/P04.png)

**Visual assessment:** teal sweater, wooden table, mug, natural smile; only one hand holding the mug, other hand at face. Good portrait but partial action.


- **sefi-1b-base** — 724.36 seconds, seed 42, 50 steps, 423,140 bytes, SHA-256 `637a854379b8947c3f326e9c695ee1641c24a233a025c58d45d80aecec6e6c89`. [Original PNG](results/sefi-1b-base/P04.png).
![P04 sefi-1b-base](results/sefi-1b-base/P04.png)

**Visual assessment:** teal sweater, ceramic mug, two-handed hold, wooden surface and window lighting present. Major realism defect: distorted nose/eyes/mouth and unnaturally elongated/merged finger forms, face looks bent downward with no gentle smile. Composition adheres but realism/hand anatomy fails. Actual512, 724.3558s total (encode9.6147, denoise710.0939, decode/save4.4400), peak5907.65MiB. Original preserved and hash verified; no selective deletion of weak cases.


- **sefi-1b-turbo** — 38.97 seconds, seed 42, 4 steps, 399,097 bytes, SHA-256 `cfcfa53c43f310e4ca7efb9e487a989e051cf88fecd9b27f2a9fda9296562cee`. [Original PNG](results/sefi-1b-turbo/P04.png).
![P04 sefi-1b-turbo](results/sefi-1b-turbo/P04.png)

**Visual assessment:** teal sweater, desk, window and a seated figure visible; no legible face, hands melted/duplicated, mug not recognizable, major realism/action failure. 38.9711s.


### P05 — text rendering

**Exact input:** A minimalist blue road sign with a white border against a clear sky. The sign reads exactly 'OPEN TODAY' in large white uppercase letters. No other text.

**Inspect:** blue sign, white border, OPEN TODAY exact, no extra text, legible.

- **eit-a** — 133.45 seconds, seed 42, 50 steps, 238,350 bytes, SHA-256 `7f0e2d491a53c56d2beecae6c5da6d2f8d184482139a1cfe8c70d1889cb4cb84`. [Original PNG](results/eit-a/P05.png).
![P05 eit-a](results/eit-a/P05.png)

**Visual assessment:** blue sign, white border and clear sky correct, but lettering is unintelligible pseudo-text rather than OPEN TODAY. Exact typography failed.


- **eit-b** — 142.55 seconds, seed 42, 50 steps, 199,539 bytes, SHA-256 `99ab66a3236545499b8ea4133bdb70b4e45476968fee41047158ccac8d08a0c7`. [Original PNG](results/eit-b/P05.png).
![P05 eit-b](results/eit-b/P05.png)

**Visual assessment:** blue road sign, white border, clear sky; pseudo-lettering does not read OPEN TODAY. Both A and B fail exact English typography.


- **eit-shared-siglip** — 190.64 seconds, seed 42, 50 steps, 255,379 bytes, SHA-256 `d5471e9a6a42e21bc29071e2a0f084d9469533345b7f7fb8f49d2b9287fcdf12`. [Original PNG](results/eit-shared-siglip/P05.png).
![P05 eit-shared-siglip](results/eit-shared-siglip/P05.png)

**Visual assessment:** blue sign and white border against pale sky, pseudo-lettering rather than exact OPEN TODAY. All three tested variants fail this text prompt.


- **eit-shared-vlm-nll** — 190.49 seconds, seed 42, 50 steps, 305,528 bytes, SHA-256 `9fbb339776c5b5d6d495ba98f16005aec026cffb08477d61073aeeb50ad85401`. [Original PNG](results/eit-shared-vlm-nll/P05.png).
![P05 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P05.png)

**Visual assessment:** blue white-bordered sign, exact requested OPEN TODAY replaced by malformed single-line glyphs. Typography fails.


- **joint-sft** — 11.93 seconds, seed 42, 50 steps, 244,333 bytes, SHA-256 `cc793c90498544dfe3ccd4a32eb092569d79d6f6481e6cd16fca18749bbfec91`. [Original PNG](results/joint-sft/P05.png).
![P05 joint-sft](results/joint-sft/P05.png)

**Visual assessment:** blue road sign white border and sky, gibberish lettering instead of OPEN TODAY; major typography failure.


- **sefi-1b-base** — 739.37 seconds, seed 42, 50 steps, 269,308 bytes, SHA-256 `ec9f1a6c5122299bb32a4ee487b6e8b67ef28623b4aa7d1c16c7b46da28f4a7b`. [Original PNG](results/sefi-1b-base/P05.png).
![P05 sefi-1b-base](results/sefi-1b-base/P05.png)

**Visual assessment:** blue sign with white border, but gibberish block shapes instead of legible "OPEN TODAY"; sign cropped at right and white background rather than clearly outdoor sky. Major exact typography failure. Actual512, 739.3700s total (encode9.9461, denoise724.0553, decode/save5.1301), peak5907.65MiB. Original hash verified.


- **sefi-1b-turbo** — 43.17 seconds, seed 42, 4 steps, 283,937 bytes, SHA-256 `cf5163094a16134f04da0f55dc13c0d085c6f86b116a03ca81f02b0911107c23`. [Original PNG](results/sefi-1b-turbo/P05.png).
![P05 sefi-1b-turbo](results/sefi-1b-turbo/P05.png)

**Visual assessment:** blue sign and white frame, but dotted/warped glyphs, no readable OPEN TODAY. 43.1689s; exact text fail.


### P06 — complex landscape

**Exact input:** A cinematic wide view of a small stone lighthouse on a rocky ocean cliff at night, storm clouds, breaking waves, a warm lantern beam cutting through sea mist, dramatic realistic lighting.

**Inspect:** stone lighthouse, rocky cliff, night, waves, warm beam.

- **eit-a** — 131.35 seconds, seed 42, 50 steps, 250,327 bytes, SHA-256 `e6130fdeb4d6cdabe2990754f076d9d7b2faed4fb24fc8a8cc2133cf1c3b7cc3`. [Original PNG](results/eit-a/P06.png).
![P06 eit-a](results/eit-a/P06.png)

**Visual assessment:** stone lighthouse, rocky ocean cliff, stormy night and waves; warm lights visible but no clearly projected lantern beam cutting through mist. Partial adherence.


- **eit-b** — 143.80 seconds, seed 42, 50 steps, 233,111 bytes, SHA-256 `f1e74c0a3e57ae1d5fa502d5efe9a347a30ff5dc6ebe0710a94c6399700c7e52`. [Original PNG](results/eit-b/P06.png).
![P06 eit-b](results/eit-b/P06.png)

**Visual assessment:** rocky offshore cliff, stone lighthouse, stormy sky, mist and breaking waves, warm lantern glow; no distinct projected light beam. Similar partial adherence to A.


- **eit-shared-siglip** — 187.10 seconds, seed 42, 50 steps, 272,532 bytes, SHA-256 `4bb3b0dcd1295844a4f6f84c6bb50ce30f1cc4d7e18da80d0691e63e31d96312`. [Original PNG](results/eit-shared-siglip/P06.png).
![P06 eit-shared-siglip](results/eit-shared-siglip/P06.png)

**Visual assessment:** dark stormy shore, rocky cliff, stone lighthouse, waves and mist; unlike A/B, strong visible warm beam projects to the left through sea mist. Better prompt adherence.


- **eit-shared-vlm-nll** — 199.44 seconds, seed 42, 50 steps, 295,270 bytes, SHA-256 `41aed169e309079a34f7321d3f4670850f6cfa9cf36b44e2470e1fe8e5f87e34`. [Original PNG](results/eit-shared-vlm-nll/P06.png).
![P06 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P06.png)

**Visual assessment:** realistic dark stormy cliff and stone lighthouse with lit amber lamp and visible beam projecting through mist, turbulent waves. Strong atmosphere, beam less defined than SigLIP.


- **joint-sft** — 12.08 seconds, seed 42, 50 steps, 263,092 bytes, SHA-256 `56e0694bea2c131946414328ff5813c932e6e63d0a56c441ff89e63e2a36432a`. [Original PNG](results/joint-sft/P06.png).
![P06 joint-sft](results/joint-sft/P06.png)

**Visual assessment:** rocky ocean at night, lighthouse and glowing lantern; waves and dark clouds visible, no distinct projected beam through mist. Partial.


- **sefi-1b-base** — 711.19 seconds, seed 42, 50 steps, 286,366 bytes, SHA-256 `6b7a7f94fd4ec54aa828c044e10e583a791f6a98a297401dd9584ab23dd2aa58`. [Original PNG](results/sefi-1b-base/P06.png).
![P06 sefi-1b-base](results/sefi-1b-base/P06.png)

**Visual assessment:** small stone lighthouse on rocky cliff, storm clouds, dramatic breaking waves and a bright golden beam through mist all visible. Strong adherence; extremely contrasty/saturated cinematic look. Actual512, 711.1901s total (encode11.2922, denoise694.1128, decode/save5.5993), peak5907.65MiB. Verified original SHA.


- **sefi-1b-turbo** — 46.36 seconds, seed 42, 4 steps, 387,043 bytes, SHA-256 `1565043c9a6106fbd209afa658c70cc5d83b8e86093c5a29b673376cc578d6ef`. [Original PNG](results/sefi-1b-turbo/P06.png).
![P06 sefi-1b-turbo](results/sefi-1b-turbo/P06.png)

**Visual assessment:** storm and dark ocean/cliff with light on right, tower-like form left and fragmented light structure right, no coherent lantern beam. Major image coherence/scene failure. 46.3581s.


### P07 — illustration

**Exact input:** A whimsical watercolor illustration of a tiny village inside a giant mushroom forest, two small cottages with warm windows, winding path, soft pastel colors, visible paper texture.

**Inspect:** mushroom forest, tiny village, two cottages, pastel watercolor, paper texture.

- **eit-a** — 133.17 seconds, seed 42, 50 steps, 400,506 bytes, SHA-256 `c9a867146e204bcb13e174ea8479cc1beffe976529f1e6308397c1fbd0a8c4e1`. [Original PNG](results/eit-a/P07.png).
![P07 eit-a](results/eit-a/P07.png)

**Visual assessment:** whimsical watercolor texture, giant mushrooms, two warm cottages and path; all major requested elements present.


- **eit-b** — 153.80 seconds, seed 42, 50 steps, 445,698 bytes, SHA-256 `6d7445eb762b7e6a065dd3c901194928b203f9fc3d9b4ea5084c65748c07192b`. [Original PNG](results/eit-b/P07.png).
![P07 eit-b](results/eit-b/P07.png)

**Visual assessment:** lovely soft watercolor paper texture, giant mushrooms, warm cottages and winding path; more than two cottages visible, unlike A's two clear cottages. Count constraint failed.


- **eit-shared-siglip** — 181.88 seconds, seed 42, 50 steps, 370,791 bytes, SHA-256 `1f4d31a5c8f7726381d701b7d701bde824176879d1896668ffa4f0914a52b089`. [Original PNG](results/eit-shared-siglip/P07.png).
![P07 eit-shared-siglip](results/eit-shared-siglip/P07.png)

**Visual assessment:** two clear cottages with warm windows, giant mushrooms, winding path, soft pastel watercolor and paper texture. Meets exact two-cottage requirement (A also did, B did not).


- **eit-shared-vlm-nll** — 214.14 seconds, seed 42, 50 steps, 417,033 bytes, SHA-256 `7f803147fae9ee4ae508e2c3d0324db85c3bcda892a442fec8b57153f0eb445d`. [Original PNG](results/eit-shared-vlm-nll/P07.png).
![P07 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P07.png)

**Visual assessment:** warm pastel watercolor with two giant mushrooms and winding path, but four visible cottages rather than exactly two. Central count fails.


- **joint-sft** — 12.21 seconds, seed 42, 50 steps, 406,510 bytes, SHA-256 `49fc62698fd8ec67baf6949a212c12862debaa52d2705030d9c50966527e1571`. [Original PNG](results/joint-sft/P07.png).
![P07 joint-sft](results/joint-sft/P07.png)

**Visual assessment:** convincing watercolor mushroom village with warm cottages, path and pastel palette; more than two cottages. Strong theme but count not exact.


- **sefi-1b-base** — 769.86 seconds, seed 42, 50 steps, 428,859 bytes, SHA-256 `92348e6e7a41efb279e37c027303cdd55c2c3a74f257ddf6f9d4197ae46e2954`. [Original PNG](results/sefi-1b-base/P07.png).
![P07 sefi-1b-base](results/sefi-1b-base/P07.png)

**Visual assessment:** paper texture and warm lit cottage windows present. Only one oversized cottage with rounded roof, no recognizable giant mushroom forest, two cottages or winding path; major count/scene failure. Resumed step32 after interrupted session; 769.8649s measured checkpoint-complete segments, encode31.6683s, denoise733.0901s, decode/save4.9169s, peak5839.04MiB. Original SHA verified.


- **sefi-1b-turbo** — 49.17 seconds, seed 42, 4 steps, 539,454 bytes, SHA-256 `df6fd46f73440373a262860a9af5d605fb604bca8f4db8557e4a1d6438799dfb`. [Original PNG](results/sefi-1b-turbo/P07.png).
![P07 sefi-1b-turbo](results/sefi-1b-turbo/P07.png)

**Visual assessment:** beige/green textured mass with tiny cottage-like details; no recognizable village in clearly identifiable glass mushroom, inconsistent illustration and malformed organic surface. 49.1714s; major failure.


### P08 — architecture

**Exact input:** A modern minimalist living room with large floor-to-ceiling windows, a cream sofa, a dark walnut coffee table, one olive tree in a terracotta pot, clean architectural photography.

**Inspect:** large windows, cream sofa, walnut table, olive tree in terracotta, coherent architecture.

- **eit-a** — 136.20 seconds, seed 42, 50 steps, 326,753 bytes, SHA-256 `36e2d5414d536fe99a0d3f4aba300c775adc47c4120d8e9ff8e2315fe12f1cbd`. [Original PNG](results/eit-a/P08.png).
![P08 eit-a](results/eit-a/P08.png)

**Visual assessment:** coherent living room, large windows, cream sofa, dark coffee table and olive-like tree in terracotta pot, close to prompt. Exact wood species not visually verifiable.


- **eit-b** — 164.63 seconds, seed 42, 50 steps, 356,400 bytes, SHA-256 `19c7a691c961da1954c51660d38e404b501f636906ec8489191a043206e0da34`. [Original PNG](results/eit-b/P08.png).
![P08 eit-b](results/eit-b/P08.png)

**Visual assessment:** big windows, cream sofa and dark coffee table correct, olive-like tree behind sofa. Terracotta pot for tree not visible (small terracotta bowl on table instead). Partial object relation; A better matched the visible potted-tree request.


- **eit-shared-siglip** — 183.93 seconds, seed 42, 50 steps, 341,302 bytes, SHA-256 `7a5e7129073af722f387b8bce50b168f53e703c08d7f460ff8642ff2865df6a4`. [Original PNG](results/eit-shared-siglip/P08.png).
![P08 eit-shared-siglip](results/eit-shared-siglip/P08.png)

**Visual assessment:** modern living room with floor-to-ceiling windows, cream sectional sofa, dark wood coffee table and visible olive-like tree in a terracotta pot. Strong requested composition; exact wood species uncertain.


- **eit-shared-vlm-nll** — 231.19 seconds, seed 42, 50 steps, 373,011 bytes, SHA-256 `effa38389dd3a2e2562578bae0937e54ce8faad421315201c62a3ee08d9a511c`. [Original PNG](results/eit-shared-vlm-nll/P08.png).
![P08 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P08.png)

**Visual assessment:** cream sofa, dark wood rectangular table, floor-to-ceiling window and olive-like tree. Sofa is not sectional and tree pot is dark rather than clearly terracotta (separate smaller plant is in terracotta). Attractive partial match.


- **joint-sft** — 12.33 seconds, seed 42, 50 steps, 334,675 bytes, SHA-256 `4b9c2a5b879721b9af5a38ab02c0ead987bd2ad65ab68f88ddf032442eba7524`. [Original PNG](results/joint-sft/P08.png).
![P08 joint-sft](results/joint-sft/P08.png)

**Visual assessment:** cream sofa, coffee table, floor-to-ceiling light windows and olive tree; tree centered behind sofa, pot hidden; dark walnut table appears lighter. Partial.


- **sefi-1b-base** — 720.29 seconds, seed 42, 50 steps, 332,362 bytes, SHA-256 `0a5762478a53fb54952315ba67e700d1caacb01dec08709d0301eef42ddf5a75`. [Original PNG](results/sefi-1b-base/P08.png).
![P08 sefi-1b-base](results/sefi-1b-base/P08.png)

**Visual assessment:** large floor-to-ceiling windows, cream sofa, dark walnut table, single terracotta potted olive-like tree; coherent minimalist interior. Strong requested elements, though tree unusually sits on tabletop and foliage stylized. Actual512, 720.2865s total (encode10.9187, denoise704.8990, decode/save4.2965), peak5984.30MiB. Original hash verified.


- **sefi-1b-turbo** — 42.32 seconds, seed 42, 4 steps, 369,978 bytes, SHA-256 `8e8cea5abeda0612cba2df265b84f389d2156d3b1dc9ca72fd98408b36522fec`. [Original PNG](results/sefi-1b-turbo/P08.png).
![P08 sefi-1b-turbo](results/sefi-1b-turbo/P08.png)

**Visual assessment:** room, cream sofa, wood table, green plant and windows approximately present, but fused/dissolved furniture/plant detail and unnatural reflections/wall texture. Partial layout, poor photorealism; 42.3168s.


### P09 — multisubject action

**Exact input:** A yellow bicycle parked beside a blue bench on a quiet city street while a small black dog walks past, a person carrying a red umbrella in the background, rainy afternoon.

**Inspect:** yellow bicycle, blue bench, black dog, red umbrella, rainy street.

- **eit-a** — 140.06 seconds, seed 42, 50 steps, 465,254 bytes, SHA-256 `f4d7fa0a3705cb0f1b57d7add011743afd15f1616b8d607e7bfad657a22e5c95`. [Original PNG](results/eit-a/P09.png).
![P09 eit-a](results/eit-a/P09.png)

**Visual assessment:** yellow bicycle, blue bench, black dog, rainy city all present. The red umbrella is floating above the bicycle, while the person in the background has a blue umbrella. Relation/attribute binding failed despite strong appearance.


- **eit-b** — 155.67 seconds, seed 42, 50 steps, 420,807 bytes, SHA-256 `332bb9aafe7da4997dd9880cea49bf6ed0f4e6a5d71ff8d7f45eb75e968ec60e`. [Original PNG](results/eit-b/P09.png).
![P09 eit-b](results/eit-b/P09.png)

**Visual assessment:** yellow bicycle, blue bench, black dog and rainy street correctly present; background person carries the red umbrella as requested. Better relation adherence than A, where red umbrella floated above the bicycle.


- **eit-shared-siglip** — 178.57 seconds, seed 42, 50 steps, 410,858 bytes, SHA-256 `64861281e851524697716f09b99307264f67742ae6df1208cc1a9d8e39e3035c`. [Original PNG](results/eit-shared-siglip/P09.png).
![P09 eit-shared-siglip](results/eit-shared-siglip/P09.png)

**Visual assessment:** correctly binds yellow bicycle, blue bench, black dog and person with red umbrella on wet street. Like B, stronger relation fidelity than A's floating red umbrella.


- **eit-shared-vlm-nll** — 228.41 seconds, seed 42, 50 steps, 438,117 bytes, SHA-256 `6df79cb104c23fb5d6fac077118a25a7b95755ee6899bf9bf727c7fed9f3bc91`. [Original PNG](results/eit-shared-vlm-nll/P09.png).
![P09 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P09.png)

**Visual assessment:** yellow bicycle next to blue bench, black dog and walking person carrying red umbrella, wet street. Clear correct object binding, strong.


- **joint-sft** — 12.47 seconds, seed 42, 50 steps, 428,278 bytes, SHA-256 `100774faa6b2c03f8db4a375928a9d3cef93a1b06179edf9cae98a1d34bfb023`. [Original PNG](results/joint-sft/P09.png).
![P09 joint-sft](results/joint-sft/P09.png)

**Visual assessment:** yellow bicycle, red umbrella and wet street; bench yellow rather than blue, dog absent. Major multiobject failure.


- **sefi-1b-base** — 762.78 seconds, seed 42, 50 steps, 395,558 bytes, SHA-256 `686bfec4f6489bff382dfc52a7ceccf5d463ed86f3077fbed5147855c3911c5c`. [Original PNG](results/sefi-1b-base/P09.png).
![P09 sefi-1b-base](results/sefi-1b-base/P09.png)

**Visual assessment:** strong color and placement of bicycle, bench, umbrella/person, and wet street; no clearly identifiable black dog. Bicycle handlebar and bench overlap/merge, anatomy of the bicycle somewhat malformed. Partial adherence. Actual 512×512, 762.7773s (encode11.0661, denoise747.0457, decode/save4.4631), peak5841.71MiB; restarted after cloud snapshot rollback lost prior uncommitted P09 progress, reported successful uninterrupted generation only. Original SHA verified.


- **sefi-1b-turbo** — 48.35 seconds, seed 42, 4 steps, 535,573 bytes, SHA-256 `2a334dd89f69b6acb609c568a7415aeb941bbe7e16710f53f4fcf840601977d7`. [Original PNG](results/sefi-1b-turbo/P09.png).
![P09 sefi-1b-turbo](results/sefi-1b-turbo/P09.png)

**Visual assessment:** yellow-bicycle/blue-bench colors but fragmented overlapping structure, missing clearly visible dog/person umbrella, distorted rainy street; 48.3537s, major visual failure.


### P10 — food macro

**Exact input:** A detailed overhead food photograph of a bowl of ramen with two halves of a soft-boiled egg, sliced scallions, noodles, shiitake mushrooms and a pair of black chopsticks on the right.

**Inspect:** ramen bowl, two egg halves, scallions and mushrooms, noodles, chopsticks on right.

- **eit-a** — 135.15 seconds, seed 42, 50 steps, 408,882 bytes, SHA-256 `a25e5dba5912bf5d3fe6ae07673df7fe7380fb0e86278c95c9430952ad3e1dd6`. [Original PNG](results/eit-a/P10.png).
![P10 eit-a](results/eit-a/P10.png)

**Visual assessment:** overhead ramen bowl, two egg halves, noodles, shiitake-like mushrooms, small green scallion pieces and black chopsticks on the right. One egg has a strange red outer edge; otherwise requested layout is good.


- **eit-b** — 152.70 seconds, seed 42, 50 steps, 393,016 bytes, SHA-256 `2521021b24cf99c784363aa05a4b74b7c8c8ff63f3cdc44ef5fbfd45ad99c108`. [Original PNG](results/eit-b/P10.png).
![P10 eit-b](results/eit-b/P10.png)

**Visual assessment:** overhead bowl with noodles, two clear soft-boiled egg halves, mushrooms and black chopsticks at right. Scallion pieces not clearly visible. Egg appearance cleaner than A's oddly colored rim, but ingredient omission.


- **eit-shared-siglip** — 181.12 seconds, seed 42, 50 steps, 412,335 bytes, SHA-256 `0a1b0b4e2032bd5072d75715c3b9b3eeb3bba9810a3da5e185e67b888df9980a`. [Original PNG](results/eit-shared-siglip/P10.png).
![P10 eit-shared-siglip](results/eit-shared-siglip/P10.png)

**Visual assessment:** overhead ramen, noodles, mushrooms and black chopsticks at right, but one egg half rather than two, green avocado-like slices instead of clear scallions. A/B both showed two egg halves; SigLIP fails number/ingredient.


- **eit-shared-vlm-nll** — 254.17 seconds, seed 42, 50 steps, 434,053 bytes, SHA-256 `a92d119f61e45f14c4dfe9d618a8e442b4b95824dca7ae11c4a45628c0e25f8f`. [Original PNG](results/eit-shared-vlm-nll/P10.png).
![P10 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P10.png)

**Visual assessment:** overhead ramen bowl, two egg halves, noodles, green scallion-like vegetables, brown mushroom-like pieces and chopsticks at right. Better egg count than SigLIP; visually strong, exact mushroom identity uncertain.


- **joint-sft** — 12.33 seconds, seed 42, 50 steps, 387,866 bytes, SHA-256 `f9f51c790f380e0c00324d3264131128ca3b3f5900fac4e2852caac22372c2b7`. [Original PNG](results/joint-sft/P10.png).
![P10 joint-sft](results/joint-sft/P10.png)

**Visual assessment:** bowl and convincing noodles with only one egg half, minced-looking topping, scallions and shiitake not clear; black chopsticks at right. Partial.


- **sefi-1b-base** — 828.76 seconds, seed 42, 50 steps, 432,266 bytes, SHA-256 `47e37196b49bf4d6a4b3ac971edc496988f4a61a7a4ee9eee495aef2b5bdc6de`. [Original PNG](results/sefi-1b-base/P10.png).
![P10 sefi-1b-base](results/sefi-1b-base/P10.png)

**Visual assessment:** exactly two egg halves, visibly sliced green leaves/scallions, mushroom-like pieces, noodles, black chopsticks on right. Strong prompt adherence and correct count, though noodles look artificially uniform and extreme saturation creates stylized rather than natural food photography. Actual512, 828.7600s (encode11.9153, denoise812.0411, decode/save4.5571), peak5930.74MiB. Original verified.


- **sefi-1b-turbo** — 39.66 seconds, seed 42, 4 steps, 521,118 bytes, SHA-256 `3627c57a2ef924093d928fc86d7937471b6d3931733f15bcec367cbdaf4ef0c2`. [Original PNG](results/sefi-1b-turbo/P10.png).
![P10 sefi-1b-turbo](results/sefi-1b-turbo/P10.png)

**Visual assessment:** approximate bowl, scallions, egg-like center and right dark cutlery; noodle/broth geometry tangled, egg count wrong and no photoreal texture; 39.6601s, major realism/count fail.


### P11 — material and light

**Exact input:** A clear glass perfume bottle with a silver cap resting on black polished marble, a single pink rose beside it, dramatic side lighting, sharp reflections, premium product photography with no lettering.

**Inspect:** clear glass bottle, silver cap, black marble, one pink rose, coherent reflections.

- **eit-a** — 149.81 seconds, seed 42, 50 steps, 242,853 bytes, SHA-256 `110e6d6e69377de5299fce634b4096944c6b11a4e096336b88f1732490ef2a95`. [Original PNG](results/eit-a/P11.png).
![P11 eit-a](results/eit-a/P11.png)

**Visual assessment:** clear reflective perfume bottle, silver cap, black veined marble, exactly one pink rose, convincing specular reflections and no visible lettering. Strong product photograph.


- **eit-b** — 156.51 seconds, seed 42, 50 steps, 278,109 bytes, SHA-256 `e0fe4a5b6ad99e1abef07f61bdbf6ed24085c3983cf433ffd8cc946fee3ce952`. [Original PNG](results/eit-b/P11.png).
![P11 eit-b](results/eit-b/P11.png)

**Visual assessment:** convincing transparent perfume bottle and silver cap, one pink rose, polished black marble and reflections, no visible lettering. Strong product image comparable to A.


- **eit-shared-siglip** — 184.52 seconds, seed 42, 50 steps, 286,420 bytes, SHA-256 `bbd4a7237dd8881c6142a9f0f465a53ba3d508e6e043d35673c0fb34e68ce410`. [Original PNG](results/eit-shared-siglip/P11.png).
![P11 eit-shared-siglip](results/eit-shared-siglip/P11.png)

**Visual assessment:** clear glass perfume bottle, metallic silver cap, single pink rose, polished black veined marble and believable reflections, no text. Strong product rendering like A/B.


- **eit-shared-vlm-nll** — 279.85 seconds, seed 42, 50 steps, 252,867 bytes, SHA-256 `9a7d9ed251339374082e89c1b9c4dcfebc2f4ff3f79ca1ec33d33b09966a2cea`. [Original PNG](results/eit-shared-vlm-nll/P11.png).
![P11 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P11.png)

**Visual assessment:** transparent perfume bottle with polished silver cap, pink rose placed beside, black marble surface and convincing reflections. Strong dark studio rendering, no added text.


- **joint-sft** — 12.15 seconds, seed 42, 50 steps, 243,501 bytes, SHA-256 `23b6ebdf28d790c11600ca5c470da8ea5f1ddda2276b6cd9de274f5d89820f8c`. [Original PNG](results/joint-sft/P11.png).
![P11 joint-sft](results/joint-sft/P11.png)

**Visual assessment:** glass perfume bottle, silver cap, pink rose, dark reflections; unwanted gibberish lettering on bottle. Partial.


- **sefi-1b-base** — 763.01 seconds, seed 42, 50 steps, 237,163 bytes, SHA-256 `0e5f3a36abf2a4e4db00f3c25402efc8aa2792a9108c0507eb74cc775a12e305`. [Original PNG](results/sefi-1b-base/P11.png).
![P11 sefi-1b-base](results/sefi-1b-base/P11.png)

**Visual assessment:** clear reflective glass bottle, shiny silver cap, single pink rose, polished black reflective surface and dramatic lighting. No visible lettering (unlike Joint SFT). Strong material/light adherence; highlights exaggerated and the surface looks almost mirrored. Actual512, 763.0098s (encode11.5372, denoise745.7697, decode/save5.4588), peak5930.74MiB. Original verified.


- **sefi-1b-turbo** — 43.85 seconds, seed 42, 4 steps, 273,407 bytes, SHA-256 `b0b8bd446bb5db954206f3de3dc46b8e16c9171c62f90e4cc531293ad171df75`. [Original PNG](results/sefi-1b-turbo/P11.png).
![P11 sefi-1b-turbo](results/sefi-1b-turbo/P11.png)

**Visual assessment:** recognizable pink rose and bottle-like glass shape on black; cap malformed, extraneous etched surface/glyphs and inconsistent reflection; partial product layout. 43.8467s.


### P12 — technical diagram

**Exact input:** A clean educational vector diagram of the water cycle, with ocean at bottom, clouds at top, a mountain on the right, blue arrows rising from the ocean and falling from clouds as rain, labels EVAPORATION and PRECIPITATION.

**Inspect:** ocean, clouds, mountain, arrows correct direction, two correct labels.

- **eit-a** — 135.62 seconds, seed 42, 50 steps, 206,934 bytes, SHA-256 `5f63aee40f432ad48da6e4bf91dec972f8b25d9c1832db7575d65172dffffa3d`. [Original PNG](results/eit-a/P12.png).
![P12 eit-a](results/eit-a/P12.png)

**Visual assessment:** ocean bottom, two clouds, mountain right and visible rain. Upward arrow exists but does not clearly originate at ocean; downward arrow not clear. Both requested labels are gibberish. Technical diagram is not accurate enough for educational use.


- **eit-b** — 153.26 seconds, seed 42, 50 steps, 193,748 bytes, SHA-256 `fd92456d098db155e26bdb0ebe3fb99e2469bf85e4f89953966b69bd66e2526f`. [Original PNG](results/eit-b/P12.png).
![P12 eit-b](results/eit-b/P12.png)

**Visual assessment:** ocean, clouds, mountain, rain and blue arrows, but mountain is central, some arrows are misdirected, labels are gibberish. Both A and B fail the educational diagram/text requirement.


- **eit-shared-siglip** — 190.32 seconds, seed 42, 50 steps, 283,403 bytes, SHA-256 `ac55194ac72accb72d8619ab7f4dd13fc80e5ac0699a7db9647adf7e33cb781c`. [Original PNG](results/eit-shared-siglip/P12.png).
![P12 eit-shared-siglip](results/eit-shared-siglip/P12.png)

**Visual assessment:** ocean bottom, clouds top, mountain right, rain and upward arrows visible; several arrows detached/misdirected and requested labels unreadable. As A/B, not a reliable water-cycle diagram.


- **eit-shared-vlm-nll** — 325.25 seconds, seed 42, 50 steps, 258,617 bytes, SHA-256 `3c2091a2b5dd22b6c29dd3ba9d1bafa049b08a4b54fe4b725338470ac4b1edaa`. [Original PNG](results/eit-shared-vlm-nll/P12.png).
![P12 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P12.png)

**Visual assessment:** ocean, mountain, clouds, rainfall and blue arrows present, but labels are pseudo-text and circulation arrows misdirected. All four text-conditioned variants tested so far fail exact diagram typography.


- **joint-sft** — 12.23 seconds, seed 42, 50 steps, 269,013 bytes, SHA-256 `06efe7a5e9ba362da17a360522812b54c4971116469a37e1124ea332cfcb1d69`. [Original PNG](results/joint-sft/P12.png).
![P12 joint-sft](results/joint-sft/P12.png)

**Visual assessment:** vector ocean, clouds, right mountain; gibberish labels and no clear correctly directed evaporation/precipitation arrows. Major diagram failure.


- **sefi-1b-base** — 755.43 seconds, seed 42, 50 steps, 189,398 bytes, SHA-256 `6cc45116148889747be0fb40023383c2deb59ff071cbc2961f0ef7b4412fd703`. [Original PNG](results/sefi-1b-base/P12.png).
![P12 sefi-1b-base](results/sefi-1b-base/P12.png)

**Visual assessment:** ocean at bottom, cloud at top and green slope/mountain on right; blue waterfall-like plume descends but no correct upward evaporation arrow or distinct directional arrowheads. Both required English labels are unreadable pseudo-text (including vertical glyphs). Major scientific diagram failure. Actual512, 755.4339s (encode11.7552, denoise738.4943, decode/save4.9904), peak5930.74MiB. Original verified.


- **sefi-1b-turbo** — 40.59 seconds, seed 42, 4 steps, 294,864 bytes, SHA-256 `31a015a1fb9813a2826dce8313048f97ae406fb31f453ca696b16718ebcf627e`. [Original PNG](results/sefi-1b-turbo/P12.png).
![P12 sefi-1b-turbo](results/sefi-1b-turbo/P12.png)

**Visual assessment:** clouds, blue water and dark slope cues but nonsensical rows of vertical marks, illegible labels, no recognizable directional water-cycle arrows; major diagram fail.


### P13 — animal anatomy

**Exact input:** A sharp wildlife photograph of a kingfisher perched on a thin branch above a river, blue and orange feathers, one small fish in its beak, soft forest background.

**Inspect:** kingfisher, branch above river, blue and orange plumage, fish in beak, coherent bird anatomy.

- **eit-a** — 128.31 seconds, seed 42, 50 steps, 325,515 bytes, SHA-256 `b7dd679dc519c2083b15ba73434615e8c1de4a05097b67b0f44eded32c65bc2d`. [Original PNG](results/eit-a/P13.png).
![P13 eit-a](results/eit-a/P13.png)

**Visual assessment:** sharply rendered kingfisher, recognizable blue/orange plumage, river and branch, coherent bird anatomy. No small fish visible in its beak, despite explicit instruction.


- **eit-b** — 170.58 seconds, seed 42, 50 steps, 294,776 bytes, SHA-256 `acd81af5b11db4e86e9b68414190c1b21ff8ec46869874f5255d28d20728ab5b`. [Original PNG](results/eit-b/P13.png).
![P13 eit-b](results/eit-b/P13.png)

**Visual assessment:** realistic blue/orange kingfisher on a branch over a river, detailed feathers and soft forest backdrop. Fish absent from beak, as with A.


- **eit-shared-siglip** — 180.23 seconds, seed 42, 50 steps, 337,721 bytes, SHA-256 `b582ee30119218e3fe5bf54b0e10373472e59313b1e0734407fe517d34167bb6`. [Original PNG](results/eit-shared-siglip/P13.png).
![P13 eit-shared-siglip](results/eit-shared-siglip/P13.png)

**Visual assessment:** recognizable blue-orange kingfisher, branch above river, forest bokeh, detailed feathers, and small fish-like prey visibly held at tip of beak. First of three to depict the prey relation; fish details small but plausible.


- **eit-shared-vlm-nll** — 522.62 seconds, seed 42, 50 steps, 299,466 bytes, SHA-256 `cb7144e5baf0857cc5d8e67bd9ea096604a74fe3069ebd0dc99e63bb7a68b4f6`. [Original PNG](results/eit-shared-vlm-nll/P13.png).
![P13 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P13.png)

**Visual assessment:** detailed blue-orange kingfisher with clear small fish visibly held at beak tip, perched on branch against dark forest bokeh. Strong prey binding as with SigLIP. **522.621s timing is a measured contention outlier**: a resume process briefly overlapped the original session in separate process namespaces, then the duplicate was stopped before it emitted an image. Only the original PNG and unique row are retained; not representative of isolated CPU inference.


- **joint-sft** — 12.15 seconds, seed 42, 50 steps, 326,604 bytes, SHA-256 `09a30a60f94c9cb1e965217f9f872e44090910bd866641b2790c203ff0ae2d47`. [Original PNG](results/joint-sft/P13.png).
![P13 joint-sft](results/joint-sft/P13.png)

**Visual assessment:** clear blue/orange kingfisher perched by river; no fish in beak. Partial.


- **sefi-1b-base** — 791.64 seconds, seed 42, 50 steps, 406,294 bytes, SHA-256 `85e657b9bc9166cfb3760b0bb0e3ff6041a1713668f48bf0269b5eed7fa25e1c`. [Original PNG](results/sefi-1b-base/P13.png).
![P13 sefi-1b-base](results/sefi-1b-base/P13.png)

**Visual assessment:** recognizable blue/orange kingfisher, branch, river and soft forest background. The supposed fish is an ambiguous dangling double-ring artifact near the beak; oversized dark eye, intensely saturated geometric plumage, and distorted beak/feet make wildlife realism weak. Partial subject adherence with major fish/realism failure. Actual512, 791.6440s (encode11.0374, denoise775.5766, decode/save4.7870), peak5930.74MiB. Original verified.


- **sefi-1b-turbo** — 37.65 seconds, seed 42, 4 steps, 339,443 bytes, SHA-256 `e7b9fa30cd39fdd602a82019c8138c3dab62f833545a799086295d2f6e12ef63`. [Original PNG](results/sefi-1b-turbo/P13.png).
![P13 sefi-1b-turbo](results/sefi-1b-turbo/P13.png)

**Visual assessment:** green backdrop, branch and orange/blue bird-like form; head/beak/feathers broken into laminated fragments, no detectable fish; 37.6455s, major animal realism failure.


### P14 — macro nature

**Exact input:** An extreme macro photograph of a dew-covered rose petal with a small ladybug near its edge, soft morning light, shallow depth of field.

**Inspect:** rose petal, dew droplets, one ladybug, macro detail, shallow focus.

- **eit-a** — 150.91 seconds, seed 42, 50 steps, 338,230 bytes, SHA-256 `191c6c459262207c89f025c901f2905b61e6af7e459db2be3706aeb01597fdde`. [Original PNG](results/eit-a/P14.png).
![P14 eit-a](results/eit-a/P14.png)

**Visual assessment:** one ladybug and detailed dew droplets in a convincing macro/shallow-focus scene. It sits closer to the middle than the edge; the petal is leaf-like and its rose identity is uncertain.


- **eit-b** — 159.84 seconds, seed 42, 50 steps, 257,058 bytes, SHA-256 `e1231d3b4569465778f6d9f9b91777b38e148f31a84a0fd7f0a19152b2d2d1f2`. [Original PNG](results/eit-b/P14.png).
![P14 eit-b](results/eit-b/P14.png)

**Visual assessment:** unmistakable red rose with dewy petals, one small ladybug near petal edge, warm light and very shallow focus. Stronger adherence than A's leaf-like petal and central ladybug.


- **eit-shared-siglip** — 181.26 seconds, seed 42, 50 steps, 298,550 bytes, SHA-256 `1a1bf7991bd70a9cebeb15d9e2d5cce9996e87a880b068181bfe93facba37299`. [Original PNG](results/eit-shared-siglip/P14.png).
![P14 eit-shared-siglip](results/eit-shared-siglip/P14.png)

**Visual assessment:** dew-covered reddish petal and one ladybug, warm macro light and shallow focus. Rose species not as unmistakable as B's full rose; ladybug not precisely at outer edge. Attractive but partial literal detail.


- **eit-shared-vlm-nll** — 250.14 seconds, seed 42, 50 steps, 315,167 bytes, SHA-256 `c7e6303b5f9dd5a538229ae59f1a82944d4e4b4f104f32852e07ca1c88a84296`. [Original PNG](results/eit-shared-vlm-nll/P14.png).
![P14 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P14.png)

**Visual assessment:** dramatic macro ladybug on dense dew-covered red petal, gold bokeh; rose identification not explicit and exact petal-edge placement partial.


- **joint-sft** — 12.00 seconds, seed 42, 50 steps, 366,964 bytes, SHA-256 `f23d062744130260743a4c28f8fc4099dab40cdeef85a69194a5a0495dea4e2c`. [Original PNG](results/joint-sft/P14.png).
![P14 joint-sft](results/joint-sft/P14.png)

**Visual assessment:** dew-covered red rose and bokeh, ladybug absent. Partial.


- **sefi-1b-base** — 797.24 seconds, seed 42, 50 steps, 436,233 bytes, SHA-256 `cff79864716d79b1d527e63d5e674205d89d17bf782fd88ddc250029e8c5119e`. [Original PNG](results/sefi-1b-base/P14.png).
![P14 sefi-1b-base](results/sefi-1b-base/P14.png)

**Visual assessment:** close-up pink petals and droplet-like highlights, strongly shallow macro composition; dark black-and-yellow blob is not anatomically recognizable as a normal ladybug (no clear legs/head). Strong color/detail but unrealistic over-textured dew and major insect failure. Actual512, 797.2357s (encode11.3568, denoise780.6690, decode/save5.0104), peak5930.74MiB. Original verified.


- **sefi-1b-turbo** — 42.46 seconds, seed 42, 4 steps, 387,364 bytes, SHA-256 `7ea6e0f078e931b1f760702ee0480eed1193c1ab62a0f36f2d3ed69962399671`. [Original PNG](results/sefi-1b-turbo/P14.png).
![P14 sefi-1b-turbo](results/sefi-1b-turbo/P14.png)

**Visual assessment:** pink macro surface and many water-droplet-like highlights; no identifiable ladybug or distinct rose petals; 42.4556s, partial texture/color, major object failure.


### P15 — urban night

**Exact input:** A rainy Tokyo alley at night with glowing neon shop signs, reflections in puddles, two pedestrians with umbrellas, documentary street photography.

**Inspect:** night alley, neon lights, wet reflections, two pedestrians, umbrellas.

- **eit-a** — 160.12 seconds, seed 42, 50 steps, 349,794 bytes, SHA-256 `7b28432984b3d2256a746e4887bcb0ed7d4ce9435832d64db7a7f546a3319d50`. [Original PNG](results/eit-a/P15.png).
![P15 eit-a](results/eit-a/P15.png)

**Visual assessment:** excellent neon reflections, rainy alley/night mood and umbrellas. More than two people are visible; signs contain stylized pseudo-text rather than clearly legible Japanese. Tokyo identity not independently verifiable.


- **eit-b** — 163.77 seconds, seed 42, 50 steps, 338,516 bytes, SHA-256 `120d90304e34b813129674776c695990ae2d815179b9e3ac26e20e6f90b3866f`. [Original PNG](results/eit-b/P15.png).
![P15 eit-b](results/eit-b/P15.png)

**Visual assessment:** rainy neon alley at night, vivid puddle reflections and umbrellas; at least four umbrella figures, not exactly two. Sign lettering is not clearly valid Japanese. Strong atmosphere but count fails.


- **eit-shared-siglip** — 187.54 seconds, seed 42, 50 steps, 367,708 bytes, SHA-256 `524e7d566561862f899b9e7eb5f17ed3ffb3ddf72b480b803bbe8f25ebf7e5b4`. [Original PNG](results/eit-shared-siglip/P15.png).
![P15 eit-shared-siglip](results/eit-shared-siglip/P15.png)

**Visual assessment:** wet night alley, warm/cool neon and realistic puddle reflections; three or more pedestrians under umbrellas rather than two. Lettering stylized and unreadable; atmosphere strong, exact count fails as A/B.


- **eit-shared-vlm-nll** — 220.99 seconds, seed 42, 50 steps, 374,069 bytes, SHA-256 `cb2c6f7c25d3965e6c59e620f9a5050a5e59d031b5f01c09af09ed3dc52bd1b4`. [Original PNG](results/eit-shared-vlm-nll/P15.png).
![P15 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P15.png)

**Visual assessment:** two visible people under umbrellas in dark narrow neon-lit wet alley, strong red/blue reflections. Correct requested count in foreground, improved over some earlier variants; neon lettering stylized.


- **joint-sft** — 12.10 seconds, seed 42, 50 steps, 377,945 bytes, SHA-256 `ac52deea1178c37f85514b526d458d284be2f08b910b7388e28493a9b1cb1515`. [Original PNG](results/joint-sft/P15.png).
![P15 joint-sft](results/joint-sft/P15.png)

**Visual assessment:** convincing neon rainy alley with puddles and umbrellas; people count not clear, neon labels gibberish. Partial.


- **sefi-1b-base** — 893.20 seconds, seed 42, 50 steps, 365,167 bytes, SHA-256 `168a52ec110de10a5fb10427ab3fc21e3ee44ba0a8384099e183de98b4ce28ae`. [Original PNG](results/sefi-1b-base/P15.png).
![P15 sefi-1b-base](results/sefi-1b-base/P15.png)

**Visual assessment:** vivid neon storefront, dark rainy setting and strong wet reflections, but central dark figure is barely identifiable and second distinct pedestrian with umbrella is not visible; no definite umbrellas. Neon lettering is unreadable, high contrast overly stylized. Partial setting adherence and pedestrian count/action failure. Actual512, 893.2029s (encode15.9031, denoise871.6053, decode/save5.3753), peak5930.74MiB. Original verified.


- **sefi-1b-turbo** — 41.17 seconds, seed 42, 4 steps, 544,767 bytes, SHA-256 `5fcc05f302a3ee69bf32bcb861695512f2e4e767a9c22fad9abc90b56276a2cb`. [Original PNG](results/sefi-1b-turbo/P15.png).
![P15 sefi-1b-turbo](results/sefi-1b-turbo/P15.png)

**Visual assessment:** neon/rain reflections and dark street suggested, but overlapping textures and no recognizable two pedestrians/umbrellas; 41.1730s, major scene coherence failure.


### P16 — daylight documentary

**Exact input:** A crowded outdoor vegetable market at midday, stalls of fresh tomatoes and leafy greens, people shopping, natural candid reportage composition.

**Inspect:** market stalls, tomatoes, leafy greens, multiple shoppers, daylight.

- **eit-a** — 145.14 seconds, seed 42, 50 steps, 493,618 bytes, SHA-256 `b3dd3dbc0f88b7878bc05ddeee038dc5287f3d241eb174472e536c83bb3cf365`. [Original PNG](results/eit-a/P16.png).
![P16 eit-a](results/eit-a/P16.png)

**Visual assessment:** stalls with abundant red tomatoes and leafy greens, many shoppers and daylight market atmosphere; coherent documentary-style composition. Background faces are small and less reliable than foreground.


- **eit-b** — 162.08 seconds, seed 42, 50 steps, 493,997 bytes, SHA-256 `abe8552c0782330b03a8d7cfbc5c9c859964ea3bc88331384556f92d8a3d496a`. [Original PNG](results/eit-b/P16.png).
![P16 eit-b](results/eit-b/P16.png)

**Visual assessment:** crowded daytime open-air market with clear tomatoes, leafy greens, market awnings and shoppers. Natural documentary layout; background faces are small and less reliable.


- **eit-shared-siglip** — 183.03 seconds, seed 42, 50 steps, 462,344 bytes, SHA-256 `6a0dadfb5b0ab05b80f0a432cc14a1f92819c15a9cbb61059ca01b6912bf6e4b`. [Original PNG](results/eit-shared-siglip/P16.png).
![P16 eit-shared-siglip](results/eit-shared-siglip/P16.png)

**Visual assessment:** dense outdoor market, many shoppers, prominent tomatoes and leafy greens under awnings. Documentary look with convincing foreground; distant faces indistinct.


- **eit-shared-vlm-nll** — 233.64 seconds, seed 42, 50 steps, 479,517 bytes, SHA-256 `c2d7bc47d87e80df1ddf53b5da74665162a0d9b396dd0e486469598815996ad9`. [Original PNG](results/eit-shared-vlm-nll/P16.png).
![P16 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P16.png)

**Visual assessment:** bustling produce market, shoppers and vendors amid vibrant tomatoes and leafy greens under outdoor canopy. Documentary-like composition; foreground details clear, distant faces less distinct. Strong.


- **joint-sft** — 12.08 seconds, seed 42, 50 steps, 538,690 bytes, SHA-256 `cc8339f3caf460e8a9a956800f6b7cd1490dcbc3acfcfd886524070c9210308f`. [Original PNG](results/joint-sft/P16.png).
![P16 joint-sft](results/joint-sft/P16.png)

**Visual assessment:** vivid crowded market with tomatoes and leafy greens, stalls and people. Strong.


- **sefi-1b-base** — 768.42 seconds, seed 42, 50 steps, 558,749 bytes, SHA-256 `4df7a638696ea0eb836084b0f95f078e1843c70c7e359143923e814c9c8f713d`. [Original PNG](results/sefi-1b-base/P16.png).
![P16 sefi-1b-base](results/sefi-1b-base/P16.png)

**Visual assessment:** colorful tomatoes, leafy greens, stall awnings and multiple shoppers clearly present. Major realism failure: many facial features are melted or duplicated, overlapping body/hand anatomies visually confused; midday cue partly present but heavily saturated/high contrast. Actual512, 768.4229s (encode12.7088, denoise751.4988, decode/save3.9973), peak5836.81MiB. First attempt lost on cloud snapshot rollback; successful measured run only, original hash verified.


- **sefi-1b-turbo** — 39.39 seconds, seed 42, 4 steps, 572,884 bytes, SHA-256 `6bcdf185f30978dceff4a23c09c9fd50c8479db1417454af0742974712303f26`. [Original PNG](results/sefi-1b-turbo/P16.png).
![P16 sefi-1b-turbo](results/sefi-1b-turbo/P16.png)

**Visual assessment:** stall-like lines and produce colors, multiple warped shapes, no coherent faces or market activity; 39.3882s, major realism failure.


### P17 — portrait expression

**Exact input:** A close-up editorial portrait of an elderly man with silver hair and round spectacles, thoughtful expression, soft side lighting, neutral textured backdrop.

**Inspect:** elderly man, silver hair, round glasses, thoughtful expression, natural facial structure.

- **eit-a** — 155.30 seconds, seed 42, 50 steps, 403,161 bytes, SHA-256 `cd1dd65fbb47462ba1eeabc258c798169f931e762c2d8aa5fb34c70744e5b3b5`. [Original PNG](results/eit-a/P17.png).
![P17 eit-a](results/eit-a/P17.png)

**Visual assessment:** elderly man with silver hair, round spectacles, thoughtful expression, neutral textured backdrop and believable side light. Facial features and wrinkles are convincing; overlapping hands look somewhat stylized.


- **eit-b** — 166.83 seconds, seed 42, 50 steps, 393,664 bytes, SHA-256 `5ea629bb1fad35ee9d0775703d898360edca0281509ce8eaebffce6793f7ea02`. [Original PNG](results/eit-b/P17.png).
![P17 eit-b](results/eit-b/P17.png)

**Visual assessment:** close-up elderly man with silver hair, round glasses, thoughtful expression and neutral warm textured background. Convincing facial detail and directional lighting; both A and B strong.


- **eit-shared-siglip** — 188.37 seconds, seed 42, 50 steps, 385,405 bytes, SHA-256 `69125e11cbd9cd71d0278378b0adcf87e1a57319cbcabd11dc22748631035bc2`. [Original PNG](results/eit-shared-siglip/P17.png).
![P17 eit-shared-siglip](results/eit-shared-siglip/P17.png)

**Visual assessment:** silver-haired elderly man with round spectacles, thoughtful face, textured neutral backdrop and soft side illumination. Strong realistic facial detail across all three.


- **eit-shared-vlm-nll** — 202.62 seconds, seed 42, 50 steps, 376,897 bytes, SHA-256 `50256fcae710780e9df4f24612b78488ed1931f1845d505172fc1544c708e9ab`. [Original PNG](results/eit-shared-vlm-nll/P17.png).
![P17 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P17.png)

**Visual assessment:** silver-haired older man in round spectacles, expressive serious face and beautifully textured skin against warm neutral backdrop. Strong portrait; matches central requested attributes.


- **joint-sft** — 12.06 seconds, seed 42, 50 steps, 375,533 bytes, SHA-256 `03e8a2ebfe73aed412c98047cc090001c80d6c73c75c81e31b4f5162139a61ba`. [Original PNG](results/joint-sft/P17.png).
![P17 joint-sft](results/joint-sft/P17.png)

**Visual assessment:** strong elderly silver-haired thoughtful portrait with natural skin; round spectacles absent. Partial.


- **sefi-1b-base** — 729.53 seconds, seed 42, 50 steps, 518,041 bytes, SHA-256 `ee9c75d2c4f9ea0f1ed311ef9bb70d1b4b854e2a8c4686f611260eb3ffdc57c0`. [Original PNG](results/sefi-1b-base/P17.png).
![P17 sefi-1b-base](results/sefi-1b-base/P17.png)

**Visual assessment:** silver hair, round spectacles and textured backdrop present; extreme crop, unnatural repeating scale-like skin texture, right eye/mouth region poorly rendered and glasses asymmetric. Major natural-face realism failure despite matching requested age/hair/accessory cues. Actual512,729.5256s (encode10.2433,denoise714.1739,decode/save4.8872), peak5962.02MiB. Original hash verified.


- **sefi-1b-turbo** — 36.68 seconds, seed 42, 4 steps, 498,815 bytes, SHA-256 `8627c7b6ba4716e0b50855e95d07a152a9593c0c567c37b92a367fbbc6da708e`. [Original PNG](results/sefi-1b-turbo/P17.png).
![P17 sefi-1b-turbo](results/sefi-1b-turbo/P17.png)

**Visual assessment:** approximates elderly head, silver hair and glasses, but metallic laminated skin, eyes and frames distorted; 36.6779s, major portrait failure.


### P18 — full-body anatomy

**Exact input:** A full-length photograph of a ballet dancer balancing on one foot in an empty dance studio, pale blue dress, arms stretched elegantly, mirror on the left.

**Inspect:** full body, one foot balancing, blue dress, coherent limbs, mirror on left.

- **eit-a** — 151.88 seconds, seed 42, 50 steps, 282,972 bytes, SHA-256 `454ecac13308708c44fcee81fc95819c46c466cb031f26cbcc7e74e7bd553005`. [Original PNG](results/eit-a/P18.png).
![P18 eit-a](results/eit-a/P18.png)

**Visual assessment:** blue dress, outstretched arms, dance studio and mirror on left. The reflected arms are lowered while the real subject's arms are extended; reflection and balance pose are physically inconsistent, and feet are clipped at lower frame.


- **eit-b** — 167.60 seconds, seed 42, 50 steps, 262,025 bytes, SHA-256 `466e7b64dc2bad220c056a8b25bd3071d0b202c56cba6a84c73029a3dd420f81`. [Original PNG](results/eit-b/P18.png).
![P18 eit-b](results/eit-b/P18.png)

**Visual assessment:** studio, pale blue dress, outstretched arms and mirror left present, but figure has three visible leg-like extensions (one down and two lateral), physically impossible pose, and mirror lacks coherent reflection. Severe anatomy failure; A's reflection also failed but did not have this obvious extra leg.


- **eit-shared-siglip** — 180.97 seconds, seed 42, 50 steps, 279,638 bytes, SHA-256 `e742e4f202e00219b2cafd471728ec5b684dae4f6da12f0d7da0d614fc4f54f6`. [Original PNG](results/eit-shared-siglip/P18.png).
![P18 eit-shared-siglip](results/eit-shared-siglip/P18.png)

**Visual assessment:** one foot en pointe and other extended, two plausible legs, graceful outstretched arms, blue tutu and mirror left. Mirror reflects blank wall, not dancer (angle could explain); better anatomical coherence than B's extra leg and A's inconsistent pose reflection.


- **eit-shared-vlm-nll** — 202.91 seconds, seed 42, 50 steps, 281,131 bytes, SHA-256 `66ef62fe3c04b1c1441a7320b660cb439036ba7b8528ca993f0af33e23f52a71`. [Original PNG](results/eit-shared-vlm-nll/P18.png).
![P18 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P18.png)

**Visual assessment:** ballet dancer balancing on pointe with one leg extended high behind/right, blue dress and arms outstretched; anatomically plausible two-leg pose, but mirror reflection omits dancer and dress not a clear tutu. Partial.


- **joint-sft** — 12.24 seconds, seed 42, 50 steps, 254,477 bytes, SHA-256 `59caa30beccfe92e1ab65f5393e1ff1fe747b1721c953ba1dcb6bc00450c025d`. [Original PNG](results/joint-sft/P18.png).
![P18 joint-sft](results/joint-sft/P18.png)

**Visual assessment:** pale-blue dress, standing dancer, arms extended; toes near frame bottom, left window rather than recognizable mirror. Partial.


- **sefi-1b-base** — 724.03 seconds, seed 42, 50 steps, 305,136 bytes, SHA-256 `ed44a49d879e8e83e5562bcbd95afdf70335f147418f7b0ca82798f23aa521fc`. [Original PNG](results/sefi-1b-base/P18.png).
![P18 sefi-1b-base](results/sefi-1b-base/P18.png)

**Visual assessment:** pale blue dress, empty studio and mirror on left, extended arms and one-foot balance all broadly present. Major anatomy failure: raised leg ends in an apparent hand-like shape rather than a foot, face distorted, right hand cropped, and supporting foot malformed. Not a realistic full-body photograph. Actual512,724.0321s (encode12.2068,denoise706.8529,decode/save4.7497), peak5962.02MiB. Original verified.


- **sefi-1b-turbo** — 38.23 seconds, seed 42, 4 steps, 295,305 bytes, SHA-256 `207913054453dc1294d7de682ec1f8d5bd3b274fdeb4b4fdd61c58703b36af52`. [Original PNG](results/sefi-1b-turbo/P18.png).
![P18 sefi-1b-turbo](results/sefi-1b-turbo/P18.png)

**Visual assessment:** studio/mirror cues and pale-blue cloth-like central shape, missing coherent dancer/body/feet and arms; 38.2350s, major anatomy/action failure.


### P19 — object interaction

**Exact input:** A child's hands carefully folding a bright yellow paper crane on a wooden table, with three sheets of colored origami paper nearby, close-up photography.

**Inspect:** hands folding paper, yellow crane, wooden table, three sheets, plausible fingers.

- **eit-a** — 147.90 seconds, seed 42, 50 steps, 342,769 bytes, SHA-256 `f3e53eb244a09439e3f46350031111a060fbe3601df16cf720bfda2c4fdac496`. [Original PNG](results/eit-a/P19.png).
![P19 eit-a](results/eit-a/P19.png)

**Visual assessment:** yellow origami shape, wooden table, one plausible child-size hand and colored paper pieces. Only one hand is visible, crane silhouette is ambiguous, and three nearby full sheets are not present.


- **eit-b** — 171.24 seconds, seed 42, 50 steps, 356,828 bytes, SHA-256 `224e72d8fdc0e72d8db0f8bb5360a3a008dbe1627ac45c1a3c56499afab104df`. [Original PNG](results/eit-b/P19.png).
![P19 eit-b](results/eit-b/P19.png)

**Visual assessment:** two child-size hands near yellow folded paper on a wooden table, three colored folded objects nearby. Hands are not actually folding the object and the yellow shape is star-like rather than a clear crane; partial action/object adherence.


- **eit-shared-siglip** — 188.05 seconds, seed 42, 50 steps, 341,783 bytes, SHA-256 `389d007b7c5981737380352c55770cd78d5fc9be37c190115d18e2f54062129c`. [Original PNG](results/eit-shared-siglip/P19.png).
![P19 eit-shared-siglip](results/eit-shared-siglip/P19.png)

**Visual assessment:** two child's hands actively pinching/folding yellow paper into a plausible bird/crane shape on wood. Four nearby colored sheets/folds rather than exactly three. Stronger action than A/B but count off.


- **eit-shared-vlm-nll** — 212.80 seconds, seed 42, 50 steps, 357,562 bytes, SHA-256 `f672c352cfbcda8cb6c2d6d36b4ccd18e163e92b9563b453e38c9cc9f37f8b15`. [Original PNG](results/eit-shared-vlm-nll/P19.png).
![P19 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P19.png)

**Visual assessment:** two hands resting behind a yellow origami bird, three nearby colored folded papers visible, but hands not actually folding or touching crane. Partial action.


- **joint-sft** — 12.04 seconds, seed 42, 50 steps, 329,605 bytes, SHA-256 `5c0d0bb4a4213c802795757abe782b79d1eb68afccbbf67a52c9332a1e275e22`. [Original PNG](results/joint-sft/P19.png).
![P19 joint-sft](results/joint-sft/P19.png)

**Visual assessment:** hands, yellow visibly folded paper and several nearby colorful fragments; folded shapes appear boats/tents rather than a bright yellow crane. Major action/object failure.


- **sefi-1b-base** — 736.02 seconds, seed 42, 50 steps, 345,943 bytes, SHA-256 `537bc9bea8d5a19e75e380a25c5b18964b85fdcbf5c5d2179584a5415e2c01e6`. [Original PNG](results/sefi-1b-base/P19.png).
![P19 sefi-1b-base](results/sefi-1b-base/P19.png)

**Visual assessment:** two hands fold bright yellow paper on a wooden table, nearby red/blue/green paper and apparent extra yellow scrap. Depicts an in-progress angular paper fold, not a recognizable crane; fingers unusually thick/distorted and crop prevents child-age verification. Partial action and color adherence, crane identity and precise number not confirmed. Actual512,736.0217s (encode11.6632,denoise719.5473,decode/save4.5493), peak5962.02MiB. Original verified.


- **sefi-1b-turbo** — 38.02 seconds, seed 42, 4 steps, 304,175 bytes, SHA-256 `b8793b59d680fb6dd75a5e59ccb38f5247bef7a0ac0bbd6e26ca62b7dea5a301`. [Original PNG](results/sefi-1b-turbo/P19.png).
![P19 sefi-1b-turbo](results/sefi-1b-turbo/P19.png)

**Visual assessment:** yellow paper-like blur on wood, hands and crane geometry not identifiable, spare colors absent; 38.0246s, major action/object failure.


### P20 — counting and color

**Exact input:** Exactly four blue coffee mugs arranged in a straight row, and exactly one orange mug at the far right, clean white background, each handle visible.

**Inspect:** four blue mugs, one orange mug, orange far right, row, handles visible.

- **eit-a** — 138.54 seconds, seed 42, 50 steps, 190,761 bytes, SHA-256 `4c633bcb1934194555ea817e19de723c487b7b67b97fa3fd5add87a09d160ee1`. [Original PNG](results/eit-a/P20.png).
![P20 eit-a](results/eit-a/P20.png)

**Visual assessment:** three fully visible blue mugs plus orange far right; partial cropped blue handle at far left suggests an extra off-frame mug. Does not meet requirement of exactly four visible blue mugs with every handle visible. Strong color and product lighting, failed strict count/composition.


- **eit-b** — 169.70 seconds, seed 42, 50 steps, 145,078 bytes, SHA-256 `ae250c6847581f0dd0fa2148af4eb05ce4d466f5cdde35d014b0913abdec1361`. [Original PNG](results/eit-b/P20.png).
![P20 eit-b](results/eit-b/P20.png)

**Visual assessment:** three visible blue mugs and orange at right, first and last edges cropped. Fourth blue mug not visible; handles not all visible. Both variants failed requested count/framing.


- **eit-shared-siglip** — 187.29 seconds, seed 42, 50 steps, 233,944 bytes, SHA-256 `4abb19cdaf65ce1056c4f8bddabb7e480487d73ec4f20ac5bbe86114c0a97c58`. [Original PNG](results/eit-shared-siglip/P20.png).
![P20 eit-shared-siglip](results/eit-shared-siglip/P20.png)

**Visual assessment:** three visible blue mugs and one orange on right, left/right clipping, dark liquid inside. Fourth blue mug absent and handles not all visible. All three fail exact count/framing.


- **eit-shared-vlm-nll** — 209.26 seconds, seed 42, 50 steps, 250,793 bytes, SHA-256 `9a37b8a8bfbbe42202dadcd4f750da4b50f5c8c6ee5c328a6389a2470ac67ce2`. [Original PNG](results/eit-shared-vlm-nll/P20.png).
![P20 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P20.png)

**Visual assessment:** two blue mugs and two orange mugs visible, clipped at edges. Requested four blue and one orange, count and framing both fail.


- **joint-sft** — 12.00 seconds, seed 42, 50 steps, 220,788 bytes, SHA-256 `3b4fdb4897957b763d468fee843bb40ac3b7366399e941ebfce6e0c44696c651`. [Original PNG](results/joint-sft/P20.png).
![P20 joint-sft](results/joint-sft/P20.png)

**Visual assessment:** exactly two blue mugs and one orange rather than requested four blue + one orange, handles visible. Major counting failure.


- **sefi-1b-base** — 792.58 seconds, seed 42, 50 steps, 179,886 bytes, SHA-256 `1bdc08d15d73eb37336ac1abb6a0d11ee427ac3ff940dc571935890600589e2f`. [Original PNG](results/sefi-1b-base/P20.png).
![P20 sefi-1b-base](results/sefi-1b-base/P20.png)

**Visual assessment:** three blue cup-like forms with visible handles, first two appear fused; zero orange mugs. White background/row broadly present but counts, orange far right and separate mug shapes failed. Actual512,792.5800s (encode11.4469,denoise776.4001,save4.4382), peak5962.02MiB. Original verified.


- **sefi-1b-turbo** — 41.46 seconds, seed 42, 4 steps, 222,599 bytes, SHA-256 `6d636aa1c50cd71aac87a02aa1035b687c97b7fcefd807639cd2571d4ac82c8d`. [Original PNG](results/sefi-1b-turbo/P20.png).
![P20 sefi-1b-turbo](results/sefi-1b-turbo/P20.png)

**Visual assessment:** three fused blue tall vessel-like shapes, partial orange on far-right blue vessel, no coherent complete handles or distinct orange mug; 41.4580s, exact count and color failure.


### P21 — nested spatial relations

**Exact input:** A green book lies underneath a small red apple on a desk. A yellow pencil sits to the right of the book. A blue vase is behind the apple.

**Inspect:** green book, red apple atop book, yellow pencil right, blue vase behind, coherent scene.

- **eit-a** — 151.39 seconds, seed 42, 50 steps, 272,616 bytes, SHA-256 `1b9882d5d3f3e4ad9155f1a19765b413be344a068cc7da314aede093245be975`. [Original PNG](results/eit-a/P21.png).
![P21 eit-a](results/eit-a/P21.png)

**Visual assessment:** green book, red apple atop it and blue vase behind it are correct; yellow pencil is at the lower-right edge but extends across the front. An unrequested yellow apple appears at right. Mostly correct relation, addition error.


- **eit-b** — 165.91 seconds, seed 42, 50 steps, 271,539 bytes, SHA-256 `7f0a954af71a243e3d4c8da6001aa0008932722479020a688e4c487e5c2c54c7`. [Original PNG](results/eit-b/P21.png).
![P21 eit-b](results/eit-b/P21.png)

**Visual assessment:** green book with red apple on top, yellow pencil to the right/front, blue vase behind; no extraneous apple. Better adherence than A, which added a yellow fruit.


- **eit-shared-siglip** — 186.63 seconds, seed 42, 50 steps, 270,978 bytes, SHA-256 `a2846721a976eb0990c44bfddacd5f1d5e14b7d27b054de6f5052c26c626b869`. [Original PNG](results/eit-shared-siglip/P21.png).
![P21 eit-shared-siglip](results/eit-shared-siglip/P21.png)

**Visual assessment:** red apple on green book, yellow pencil at right foreground, blue vase behind apple. Correct all requested objects and relative positions; better than A's extra apple.


- **eit-shared-vlm-nll** — 211.41 seconds, seed 42, 50 steps, 290,933 bytes, SHA-256 `46265862245d4e3f92a1edbe38b265e4aec9e79dbec7717fd5038761806e92b1`. [Original PNG](results/eit-shared-vlm-nll/P21.png).
![P21 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P21.png)

**Visual assessment:** red apple on green book, yellow pencil right, blue vase behind, correct nested positions. Strong.


### P22 — attribute binding

**Exact input:** Two cats sitting side by side: the left cat is white with a red collar, and the right cat is black with a blue collar. Plain background, photographic detail.

**Inspect:** two cats, white left cat, red collar left, black right cat, blue collar right.

- **eit-a** — 125.48 seconds, seed 42, 50 steps, 283,090 bytes, SHA-256 `9610fecf2a3488956cfd6199f9e9e108d85fc19177e39cccf00623906512ff33`. [Original PNG](results/eit-a/P22.png).
![P22 eit-a](results/eit-a/P22.png)

**Visual assessment:** exact two-cat scene, white cat on left with red collar, black cat on right with blue collar, plain background. Strong attribute binding on this simpler prompt.


- **eit-b** — 168.46 seconds, seed 42, 50 steps, 317,983 bytes, SHA-256 `6d719d9a08a29d343e366d4cfe23c6a8b0d56f7a161508dc247a781e07c6f762`. [Original PNG](results/eit-b/P22.png).
![P22 eit-b](results/eit-b/P22.png)

**Visual assessment:** exact pair of two cats, white on left with red collar and black on right with blue collar. Both variants pass this simpler attribute-binding test.


- **eit-shared-siglip** — 178.22 seconds, seed 42, 50 steps, 298,426 bytes, SHA-256 `f6d0f2ea73d479ad9141d8f62a7ccb40e528fcba504221200692bbe3885ebf61`. [Original PNG](results/eit-shared-siglip/P22.png).
![P22 eit-shared-siglip](results/eit-shared-siglip/P22.png)

**Visual assessment:** white cat left and black cat right correctly, but white cat has no visible collar and black cat wears a red-and-blue collar. Incorrect color-to-object binding.


- **eit-shared-vlm-nll** — 230.31 seconds, seed 42, 50 steps, 317,301 bytes, SHA-256 `1bf719afa4d0778e365e763faaa8918ba61e2ddd5b4670e8ddc3afd08f6c760e`. [Original PNG](results/eit-shared-vlm-nll/P22.png).
![P22 eit-shared-vlm-nll](results/eit-shared-vlm-nll/P22.png)

**Visual assessment:** white left cat, black right cat, blue/red collar on black cat only; white cat has no red collar. Color/attribute binding fails.


### P23 — negative constraint

**Exact input:** A clean minimalist breakfast table with a single empty white plate and a stainless steel fork on the left. No food, no cup, no knife.

**Inspect:** one empty plate, fork on left, no food, no cup, no knife.

- **eit-a** — 129.85 seconds, seed 42, 50 steps, 231,711 bytes, SHA-256 `34285578c90e124eaf291bda054b0717343ea49558171cef9107110a2d9847b1`. [Original PNG](results/eit-a/P23.png).
![P23 eit-a](results/eit-a/P23.png)

**Visual assessment:** one empty plate and fork at left, no food or knife, but an expressly forbidden white cup appears at upper left. Negative constraint failed.


- **eit-b** — 169.64 seconds, seed 42, 50 steps, 257,586 bytes, SHA-256 `0f21c92998bcf2f5233696f3d5972e2269baa8581bf75935c3c9ca0aa6f9771c`. [Original PNG](results/eit-b/P23.png).
![P23 eit-b](results/eit-b/P23.png)

**Visual assessment:** empty white plate and fork on left, no food or knife; a glass/drinking vessel appears upper-right despite no cup constraint. Both variants add an unrequested vessel (A a mug, B a glass).


- **eit-shared-siglip** — 181.31 seconds, seed 42, 50 steps, 257,645 bytes, SHA-256 `9ad827cf46b4cea0a1fed733be9f4753cfe527711662ed3f805458b5ea61989b`. [Original PNG](results/eit-shared-siglip/P23.png).
![P23 eit-shared-siglip](results/eit-shared-siglip/P23.png)

**Visual assessment:** empty white plate and correct fork on left, but coffee cup and saucer appear at upper right despite explicit no cup. No food or knife. Negative constraint fails.


### P24 — typography simple

**Exact input:** A bold flat poster with a bright yellow background and black text reading exactly 'MAKE IT SIMPLE'. Large centered lettering, no other text.

**Inspect:** yellow background, black letters, exact text, centered, no extra text.

- **eit-a** — 136.09 seconds, seed 42, 50 steps, 278,516 bytes, SHA-256 `09a67566b59aba4d86aac22091c7d27478971d5c368d1927dd53f57c8b113892`. [Original PNG](results/eit-a/P24.png).
![P24 eit-a](results/eit-a/P24.png)

**Visual assessment:** correct yellow background, bold black centered typography, but pseudo-lettering does not read MAKE IT SIMPLE. Exact text failed.


- **eit-b** — 169.04 seconds, seed 42, 50 steps, 241,254 bytes, SHA-256 `a340eef48267643187549f2856ee8997a45673aacbf483a15920c1a7af6389df`. [Original PNG](results/eit-b/P24.png).
![P24 eit-b](results/eit-b/P24.png)

**Visual assessment:** bold centered black typography on yellow, but pseudo-letters resemble EBILH FIRRE rather than MAKE IT SIMPLE. Both variants fail exact English text.


- **eit-shared-siglip** — 182.57 seconds, seed 42, 50 steps, 294,661 bytes, SHA-256 `9932497638ce4560c591a0ffc54a641566740dbf3470eb0821a7808c7796fe66`. [Original PNG](results/eit-shared-siglip/P24.png).
![P24 eit-shared-siglip](results/eit-shared-siglip/P24.png)

**Visual assessment:** attractive yellow poster with centered heavy black pseudo-lettering; does not read MAKE IT SIMPLE. Exact typography fails.


### P25 — typography bilingual Chinese

**Exact input:** A red lantern hanging outside a traditional tea shop, with a simple white sign reading exactly '茶馆' in black Chinese characters. No other writing.

**Inspect:** red lantern, tea shop, white sign, exact 茶馆, no extra writing.

- **eit-a** — 129.11 seconds, seed 42, 50 steps, 251,099 bytes, SHA-256 `0787167798f079fb0e84df9e58f0128f2e9a698c6c229d22d7dc008e204292d0`. [Original PNG](results/eit-a/P25.png).
![P25 eit-a](results/eit-a/P25.png)

**Visual assessment:** red lantern and traditional wood-front shop, white sign with black character-like marks. The sign contains several extra symbols and is not exactly 茶馆. Failed bilingual text constraint.


- **eit-b** — 167.17 seconds, seed 42, 50 steps, 284,646 bytes, SHA-256 `8c0d28ddebc448ebcc87de1f9a9d3afc7fd1a08d8e24d92a4ff5945c7480f158`. [Original PNG](results/eit-b/P25.png).
![P25 eit-b](results/eit-b/P25.png)

**Visual assessment:** red lantern and traditional tea-shop-like wood interior; black character-like writing on lantern instead of white sign. Not exactly 茶馆. Both variants fail requested Chinese text, B also misses sign material/location.


- **eit-shared-siglip** — 175.43 seconds, seed 42, 50 steps, 351,260 bytes, SHA-256 `28f1ae1f1b0a139e979ee968cc80d7269be2808864220be6287e0cf5813acbd1`. [Original PNG](results/eit-shared-siglip/P25.png).
![P25 eit-shared-siglip](results/eit-shared-siglip/P25.png)

**Visual assessment:** traditional shop entrance, red hanging lantern and white sign with two black pseudo-Chinese glyphs; not the exact 茶馆, and extra writing on lantern. Exact typography fails.


### P26 — typography Hindi

**Exact input:** A clean white cafe sign with large navy Devanagari text reading exactly 'नमस्ते', hanging on a warm wooden wall. No additional text.

**Inspect:** white sign, navy letters, exact नमस्ते, wooden wall, no additional text.

- **eit-a** — 137.41 seconds, seed 42, 50 steps, 278,724 bytes, SHA-256 `1cc98c7f2f5d1f685e4d3842e1aeaec9d8ffecc07f189849dcdb6ee6f37cf796`. [Original PNG](results/eit-a/P26.png).
![P26 eit-a](results/eit-a/P26.png)

**Visual assessment:** white café sign on wooden wall with dark navy marks, but not readable Devanagari नमस्ते; extra ornamentation and many pseudo-Latin letters. Exact Hindi failed.


- **eit-b** — 171.51 seconds, seed 42, 50 steps, 311,130 bytes, SHA-256 `aaff3e17f977755147fe01888f39db5c64cc13c83fd33013a1a2395ba7a76811`. [Original PNG](results/eit-b/P26.png).
![P26 eit-b](results/eit-b/P26.png)

**Visual assessment:** white hanging sign, wood wall and navy lettering present; pseudo-Latin text rather than Devanagari नमस्ते. Exact Hindi failed.


- **eit-shared-siglip** — 179.61 seconds, seed 42, 50 steps, 314,197 bytes, SHA-256 `f2ce75832fca823ab6422ef4b1b4c125e7bf5a918f40fec9344176280558dc4b`. [Original PNG](results/eit-shared-siglip/P26.png).
![P26 eit-shared-siglip](results/eit-shared-siglip/P26.png)

**Visual assessment:** correctly renders white sign, navy color, wood wall; multiple lines of mixed pseudo-script, not Devanagari नमस्ते. Exact text fails.


### P27 — typography Bengali

**Exact input:** A simple blue poster with white Bengali letters reading exactly 'স্বাগতম', centered with a thin border. No other text or icons.

**Inspect:** blue poster, white Bengali letters, exact স্বাগতম, centered border, no extra graphics.

- **eit-a** — 146.41 seconds, seed 42, 50 steps, 254,444 bytes, SHA-256 `85271f5cab88d6fa8da3815a52bab12a904e3b70dc9f08d4c20cc26d7771dac3`. [Original PNG](results/eit-a/P27.png).
![P27 eit-a](results/eit-a/P27.png)

**Visual assessment:** blue poster with white border and white marks, but symbols resemble malformed East Asian characters, not the requested Bengali স্বাগতম. Exact Bengali failed.


- **eit-b** — 166.53 seconds, seed 42, 50 steps, 293,125 bytes, SHA-256 `c65393bc285a1eaf7904caea2743658d915a4a90f6d66ecd40435434eaca1e08`. [Original PNG](results/eit-b/P27.png).
![P27 eit-b](results/eit-b/P27.png)

**Visual assessment:** blue poster and white border/marks correct, but symbols are pseudo East-Asian shapes rather than Bengali স্বাগতম; exact Bengali failed.


- **eit-shared-siglip** — 187.93 seconds, seed 42, 50 steps, 327,936 bytes, SHA-256 `0b96772748e0c6b50cf29fea1691f0a275d7a8d2d8c036796b986996c850b61d`. [Original PNG](results/eit-shared-siglip/P27.png).
![P27 eit-shared-siglip](results/eit-shared-siglip/P27.png)

**Visual assessment:** blue poster/white framed glyphs, but glyphs resemble distorted East Asian script rather than Bengali স্বাগতম; extra pseudo-text. Exact text fails.


### P28 — typography numeric

**Exact input:** A clean digital alarm clock on a bedside table displaying exactly '07:45' in bright green digits, dim bedroom light.

**Inspect:** alarm clock, exact 07:45, green digits, bedside table, dim light.

- **eit-a** — 138.93 seconds, seed 42, 50 steps, 274,830 bytes, SHA-256 `a16a48f6774d739187f6a32636cacb1c2d510b5fe658b503d4dfca39be1a663e`. [Original PNG](results/eit-a/P28.png).
![P28 eit-a](results/eit-a/P28.png)

**Visual assessment:** alarm clock, green digital segments, bedside table and dim bedroom are present. Display has malformed digits (appears like 03:353) rather than exact 07:45. Numeric text rendering failed.


- **eit-b** — 170.14 seconds, seed 42, 50 steps, 250,698 bytes, SHA-256 `d2c4e7dc837927a189a710e3daf113ae9275d34f6c84ddc0f78ba836d649bccc`. [Original PNG](results/eit-b/P28.png).
![P28 eit-b](results/eit-b/P28.png)

**Visual assessment:** digital alarm clock by bed, green segments and dim light, but display resembles malformed 08:30 plus extra marks rather than 07:45. Neither A nor B passes the exact numeric request.


- **eit-shared-siglip** — 182.10 seconds, seed 42, 50 steps, 265,887 bytes, SHA-256 `d8d9a8d1fb739ac9c30523eb8321d87d6e758a13a8fe2a3eae2204320b956665`. [Original PNG](results/eit-shared-siglip/P28.png).
![P28 eit-shared-siglip](results/eit-shared-siglip/P28.png)

**Visual assessment:** bedside alarm clock in believable dim room with green digital segments, but two rows of malformed digits instead of 07:45. Exact numeric typography fails.


### P29 — document layout

**Exact input:** A minimal book cover on a neutral background with the title 'THE QUIET FOREST' and author line 'MAYA SEN', centered over a green woodland illustration.

**Inspect:** book cover, exact title, exact author, green forest illustration, centered hierarchy.

- **eit-a** — 151.32 seconds, seed 42, 50 steps, 368,480 bytes, SHA-256 `9bdbae933890fc2d1dcc90e8227e179d0908bdc735dceed921ca3a5c06cbd3f7`. [Original PNG](results/eit-a/P29.png).
![P29 eit-a](results/eit-a/P29.png)

**Visual assessment:** book cover, green forest illustration, centered layout and neutral background are correct, but title is gibberish and exact author line missing. Typography failed.


- **eit-b** — 164.56 seconds, seed 42, 50 steps, 295,973 bytes, SHA-256 `9102c0b287145442cc10c7aa5d94d69e5780d54f7c1028cc5f2be0cce5332684`. [Original PNG](results/eit-b/P29.png).
![P29 eit-b](results/eit-b/P29.png)

**Visual assessment:** minimalist book cover and green forest artwork, centered typography. Title pseudo-text and no exact MAYA SEN author line. Both variants fail.


- **eit-shared-siglip** — 197.49 seconds, seed 42, 50 steps, 342,965 bytes, SHA-256 `608d23aae2561ec6c0ff877285942fd5724dae51de428e0299775a5cabae6cba`. [Original PNG](results/eit-shared-siglip/P29.png).
![P29 eit-shared-siglip](results/eit-shared-siglip/P29.png)

**Visual assessment:** centered tan book cover, green woodland illustration and serif title-like glyphs. Neither THE QUIET FOREST nor MAYA SEN is legible. Exact title/author typography fails.


### P30 — architectural geometry

**Exact input:** A symmetrical white marble hallway with repeating archways and a checkerboard floor, centered vanishing point, soft natural illumination.

**Inspect:** white marble hallway, repeating arches, checkerboard floor, symmetry, perspective.

- **eit-a** — 160.04 seconds, seed 42, 50 steps, 264,992 bytes, SHA-256 `babf92215cc2a0fa2ed648c25c8f8c1ef3a5573fe2bbead335a4f8df3065ce89`. [Original PNG](results/eit-a/P30.png).
![P30 eit-a](results/eit-a/P30.png)

**Visual assessment:** symmetrical white marble corridor, repeated arches, centered vanishing point and soft light are convincing. Floor has a checkered/diamond mosaic in the foreground rather than a perfectly regular checkerboard. Mostly strong architecture.


- **eit-b** — 169.57 seconds, seed 42, 50 steps, 293,057 bytes, SHA-256 `5c793e560b66448bf85cda4700f0daeadf0d7a7b185f3ef2b140923b5b0aa495`. [Original PNG](results/eit-b/P30.png).
![P30 eit-b](results/eit-b/P30.png)

**Visual assessment:** symmetrical white marble hallway and repeating arches, central vanishing point, soft daylight. Checkered floor shows warped/diamond-like irregularities near foreground; mostly strong architecture, as A.


- **eit-shared-siglip** — 192.76 seconds, seed 42, 50 steps, 269,513 bytes, SHA-256 `59768a71cc489f95e3a54321b96c00ad6396b251e02aab90e18ef9bce66198b1`. [Original PNG](results/eit-shared-siglip/P30.png).
![P30 eit-shared-siglip](results/eit-shared-siglip/P30.png)

**Visual assessment:** long symmetrical bright white marble hallway with repeating archways, pale checkerboard, strong central perspective and diffuse illumination. Checker squares noticeably warp in foreground; composition otherwise closely matches.


### P31 — interior night

**Exact input:** A cozy reading corner at night with a deep green armchair, a warm floor lamp, a bookshelf and a large rainy window, realistic interior photography.

**Inspect:** green armchair, floor lamp, bookshelf, rainy window, warm interior.

- **eit-a** — 172.26 seconds, seed 42, 50 steps, 292,564 bytes, SHA-256 `a9ca40f112bc9df70c32914ec1278005b29af05845fd81f399c33fef070fefca`. [Original PNG](results/eit-a/P31.png).
![P31 eit-a](results/eit-a/P31.png)

**Visual assessment:** warm cozy night reading corner, green armchair, bookshelf and rain visible on large window. Lamp is on a table, not a floor lamp. Strong atmosphere, one object-type error.


- **eit-b** — 168.62 seconds, seed 42, 50 steps, 234,879 bytes, SHA-256 `64ff2a774ea6b19bd46e8f8f5d82000015f7e0190104c3fae06087c9e7939644`. [Original PNG](results/eit-b/P31.png).
![P31 eit-b](results/eit-b/P31.png)

**Visual assessment:** green armchair, shelves, rainy dark window and warm lamp create cozy reading nook. Lamp appears table-mounted beside chair instead of floor lamp; same object-type issue as A.


- **eit-shared-siglip** — 195.26 seconds, seed 42, 50 steps, 304,975 bytes, SHA-256 `50358256cc265f33027ccd16b6eaf87c46e3048d6ce3d2f0e1f2b71f34cfdeb5`. [Original PNG](results/eit-shared-siglip/P31.png).
![P31 eit-shared-siglip](results/eit-shared-siglip/P31.png)

**Visual assessment:** deep green armchair, warm glowing floor lamp, bookshelf and rainy night window. Strong cozy photographic composition, though chair is slightly too dark.


### P32 — architecture exterior

**Exact input:** A contemporary glass house beside a calm lake, a wooden deck and tall birch trees, reflection in water, bright overcast sky.

**Inspect:** glass house, lake, wooden deck, birches, coherent reflection.

- **eit-a** — 161.88 seconds, seed 42, 50 steps, 423,760 bytes, SHA-256 `1f23ace4afcf5335f0a66f25d11753b0ad26f2d0e0468fb4160442d00d0a5672`. [Original PNG](results/eit-a/P32.png).
![P32 eit-a](results/eit-a/P32.png)

**Visual assessment:** contemporary glass house, lake, timber deck, recognizable birches, overcast sky and coherent mirror reflection. Strong architectural and material adherence.


- **eit-b** — 157.69 seconds, seed 42, 50 steps, 469,732 bytes, SHA-256 `7643a001e0a16a498607933477358eb9fcdb78cfb563ab8ed1b0916049261eab`. [Original PNG](results/eit-b/P32.png).
![P32 eit-b](results/eit-b/P32.png)

**Visual assessment:** glass lakeside house, deck, birches, overcast sky and strong coherent reflections. Architecture and materials render convincingly in both A/B.


- **eit-shared-siglip** — 195.94 seconds, seed 42, 50 steps, 440,808 bytes, SHA-256 `b87b8100531d22a69ac8db021ffbecbbee6ca93e0fa0ab3218d18e184f4ef0c3`. [Original PNG](results/eit-shared-siglip/P32.png).
![P32 eit-shared-siglip](results/eit-shared-siglip/P32.png)

**Visual assessment:** minimalist glass house on wooden deck near calm lake, tall birches and bright overcast sky. Reflections convincingly align with building and trees; strong.


### P33 — landscape weather

**Exact input:** A sweeping alpine landscape with a winding turquoise river, rocky peaks covered in snow, golden autumn trees and distant mist.

**Inspect:** turquoise river, snowy rocky peaks, gold autumn trees, mist, depth.

- **eit-a** — 164.68 seconds, seed 42, 50 steps, 477,416 bytes, SHA-256 `5500254d62f76bae977962ae27e2697b64699172efef221c1ec99be5bd647e19`. [Original PNG](results/eit-a/P33.png).
![P33 eit-a](results/eit-a/P33.png)

**Visual assessment:** dramatic snowy alpine peaks, winding turquoise river, golden autumn woodland and mist, with strong depth. All requested visual elements present.


- **eit-b** — 165.71 seconds, seed 42, 50 steps, 480,431 bytes, SHA-256 `f709ff47f5c3ed50add87074c497ad0b5b79f8820c3b6dcab746841fb935e809`. [Original PNG](results/eit-b/P33.png).
![P33 eit-b](results/eit-b/P33.png)

**Visual assessment:** turquoise winding alpine river, snowy rocky peaks, autumn-gold forest and distant mist; strong photorealistic landscape like A.


- **eit-shared-siglip** — 201.41 seconds, seed 42, 50 steps, 497,743 bytes, SHA-256 `87879923b3328b975c753e0235c677e3f68ac9e174f1e27b444923175af530ce`. [Original PNG](results/eit-shared-siglip/P33.png).
![P33 eit-shared-siglip](results/eit-shared-siglip/P33.png)

**Visual assessment:** winding turquoise river between rocky banks, gold autumn trees, snow-dusted rugged peaks and plausible mist. Strong composition, a few tiny unnatural colored specks on vegetation.


### P34 — aerial

**Exact input:** A top-down aerial photograph of a lush green tea plantation with curved terraced rows and a narrow path winding through them.

**Inspect:** aerial top-down view, green tea plantation, curved rows, winding path, coherent geometry.

- **eit-a** — 174.84 seconds, seed 42, 50 steps, 425,056 bytes, SHA-256 `3b903abf3ef2d3762a46dd14de4d849dcac11b3bddf8c24d7ee1dfaf1f162861`. [Original PNG](results/eit-a/P34.png).
![P34 eit-a](results/eit-a/P34.png)

**Visual assessment:** top-down curved green plantation rows and winding pale path, clean graphic aerial composition. Foliage strongly resembles trimmed plantation crops, although tea species isn't verifiable from above.


- **eit-b** — 168.60 seconds, seed 42, 50 steps, 564,716 bytes, SHA-256 `722e7aa3d6aada1e85a558d2260ab5ea7d86ea5b2623432a8ebd923298c27b64`. [Original PNG](results/eit-b/P34.png).
![P34 eit-b](results/eit-b/P34.png)

**Visual assessment:** aerial view of vivid green curved plantation terraces and winding paths. Some extra branching paths rather than one narrow path; plant species not verifiable from aerial image. Overall strong composition.


- **eit-shared-siglip** — 199.39 seconds, seed 42, 50 steps, 530,065 bytes, SHA-256 `6f4403e033bfe183ee7c1c715c8e2d6223b06b84ce0cb22a50d9c37b839d2bc2`. [Original PNG](results/eit-shared-siglip/P34.png).
![P34 eit-shared-siglip](results/eit-shared-siglip/P34.png)

**Visual assessment:** near-top-down aerial view of green curved tea rows and a pale winding path branching through them. Strong terrain/plant structure.


### P35 — cinematic science fiction

**Exact input:** A cinematic futuristic train station on a distant planet with one sleek silver train, high curved glass roof, a violet sky and tiny travelers, realistic scale.

**Inspect:** train station, silver train, curved glass roof, violet sky, small travelers.

- **eit-a** — 187.21 seconds, seed 42, 50 steps, 383,909 bytes, SHA-256 `697e25c7786d8b39fc52e8849abe62d90db105e10bd014397e8d3db9cc11c90b`. [Original PNG](results/eit-a/P35.png).
![P35 eit-a](results/eit-a/P35.png)

**Visual assessment:** sleek silver train, futuristic platform, huge curved glazed/mesh roof, violet sky with distant planet, and small travelers. Strong cinematic scale and adherence.


- **eit-b** — 167.21 seconds, seed 42, 50 steps, 366,395 bytes, SHA-256 `a2be5f22402638ca22f6c27b21586ac03a536e3af8181d6cf0fd18de679eef8c`. [Original PNG](results/eit-b/P35.png).
![P35 eit-b](results/eit-b/P35.png)

**Visual assessment:** cinematic silver train in a huge curved glass-like structure, violet planetary sky and small travelers; coherent dramatic science-fiction scale. Both A/B strong.


- **eit-shared-siglip** — 213.35 seconds, seed 42, 50 steps, 374,867 bytes, SHA-256 `0952fc075b76093c6a4e1a05c46066ad0d9f6d95451f9def26b11be3f6481990`. [Original PNG](results/eit-shared-siglip/P35.png).
![P35 eit-shared-siglip](results/eit-shared-siglip/P35.png)

**Visual assessment:** one sleek silver train under giant curved glass canopy, purple sky and small travelers. Strong cinematic sci-fi scene; foreground slightly dark.


### P36 — fantasy

**Exact input:** A painterly fantasy illustration of a floating island with an ancient library and waterfall spilling into clouds, warm magical lanterns, richly detailed.

**Inspect:** floating island, ancient library, waterfall, clouds, warm lanterns.

- **eit-a** — 176.14 seconds, seed 42, 50 steps, 398,933 bytes, SHA-256 `7977e12fcde7af46d51b83c7e6c43cb6723ebbf77d96fa03d3db1119d9d0270d`. [Original PNG](results/eit-a/P36.png).
![P36 eit-a](results/eit-a/P36.png)

**Visual assessment:** painted floating island, oversized antique library/bookshelves, waterfall pouring into clouds and warm floating lanterns. Detailed, readable fantasy composition.


- **eit-b** — 165.82 seconds, seed 42, 50 steps, 350,493 bytes, SHA-256 `c76d4c36c223f5c3713ec8d266b229bbe3cec7a81399541ab1306044d00361ee`. [Original PNG](results/eit-b/P36.png).
![P36 eit-b](results/eit-b/P36.png)

**Visual assessment:** painterly floating island with ornate book-lined library, waterfalls, illuminated lanterns and amber clouds. Strong fantasy adherence, darker mood than A.


- **eit-shared-siglip** — 195.82 seconds, seed 42, 50 steps, 398,159 bytes, SHA-256 `994981b44a8ff8d3c743e1b71351478d2bcc5ece883e762c886bc4a894f07840`. [Original PNG](results/eit-shared-siglip/P36.png).
![P36 eit-shared-siglip](results/eit-shared-siglip/P36.png)

**Visual assessment:** ancient classical library with shelves, floating rocky island, flowing waterfall, golden lanterns and rich orange clouds. Strong magical painterly scene.


### P37 — historical painting

**Exact input:** An oil painting of a Renaissance-era harbor with wooden sailing ships, stone buildings, and merchants in period clothing under a pale morning sky.

**Inspect:** harbor, wooden ships, stone buildings, period clothing, oil painting.

- **eit-a** — 164.30 seconds, seed 42, 50 steps, 420,092 bytes, SHA-256 `bb0572fc91922783354394fc1eb1b47fc835c5d5e53a59dbe9bb0dd3d8822429`. [Original PNG](results/eit-a/P37.png).
![P37 eit-a](results/eit-a/P37.png)

**Visual assessment:** sepia oil-painting harbor, wooden sailboats, stone buildings and period-style merchants, pale morning sky. Era is plausible aesthetically, not historically verified.


- **eit-b** — 162.38 seconds, seed 42, 50 steps, 420,850 bytes, SHA-256 `f52f7e63c7937a080f660914ecedcedc5ecbcc83b2c81522db7c758f2a7523d8`. [Original PNG](results/eit-b/P37.png).
![P37 eit-b](results/eit-b/P37.png)

**Visual assessment:** warm oil-paint-like harbor with wooden ships, stone buildings, merchants in period-inspired garments and pale sky. Visually plausible style, historical exactness unverified.


- **eit-shared-siglip** — 194.16 seconds, seed 42, 50 steps, 402,620 bytes, SHA-256 `19a7fee666dedf8b234f2db6e9214de74930a3d5d383498ed9113fdaf0a2cf7d`. [Original PNG](results/eit-shared-siglip/P37.png).
![P37 eit-shared-siglip](results/eit-shared-siglip/P37.png)

**Visual assessment:** period-style harbor painting, wooden tall ships, stone town, groups of merchants and pale warm morning sky. Visually coherent, though exact Renaissance historical accuracy not independently established.


### P38 — anime style

**Exact input:** An original anime-style illustration of a young adult musician playing a violin on a rooftop at sunset, city skyline, wind moving the scarf, clean expressive line art.

**Inspect:** adult musician, violin, rooftop, city sunset, clean line art.

- **eit-a** — 169.29 seconds, seed 42, 50 steps, 422,770 bytes, SHA-256 `0ea27c094111a8b4879b405df32d1aaf2f95db7c352437449d71fa4eecaba65d`. [Original PNG](results/eit-a/P38.png).
![P38 eit-a](results/eit-a/P38.png)

**Visual assessment:** original anime-style rooftop violinist, flowing red scarf, city skyline and warm sunset. Strong expressive linework; some instrument/hand details simplified rather than physically precise.


- **eit-b** — 166.94 seconds, seed 42, 50 steps, 578,321 bytes, SHA-256 `b9a56c1687591520192f3dc0594c4620c0398cb540db83b6755a6259a66ae1b5`. [Original PNG](results/eit-b/P38.png).
![P38 eit-b](results/eit-b/P38.png)

**Visual assessment:** expressive anime linework, musician playing violin on rooftop, flowing scarf, city and orange sunset. Instrument/hand stylization minor; composition strong.


- **eit-shared-siglip** — 192.05 seconds, seed 42, 50 steps, 619,392 bytes, SHA-256 `e6dff6b3aa44c66eef9ccbac646e43c3f7a996e07638338f3fe565481b03eab6`. [Original PNG](results/eit-shared-siglip/P38.png).
![P38 eit-shared-siglip](results/eit-shared-siglip/P38.png)

**Visual assessment:** expressive anime-style violinist on city rooftop with red flowing scarf and orange sunset. Bow/instrument relationship plausible, clean ink with textured shading; eye outline somewhat stylized.


### P39 — pixel art

**Exact input:** A crisp pixel-art scene of a little seaside town at dusk with a lighthouse, colorful rooftops and a small sailboat, limited palette, clearly visible square pixels.

**Inspect:** pixel style, seaside town, lighthouse, rooftops, one sailboat.

- **eit-a** — 162.11 seconds, seed 42, 50 steps, 471,531 bytes, SHA-256 `bd137aba436bf41d3ea4e0e164f612f2221da64fcdfd665ed0b3d83a929f104c`. [Original PNG](results/eit-a/P39.png).
![P39 eit-a](results/eit-a/P39.png)

**Visual assessment:** colorful pixel-art seaside town, lighthouse, red rooftops, dusk and one visible small sailboat. Clear pixel/dither aesthetic and excellent composition.


- **eit-b** — 165.46 seconds, seed 42, 50 steps, 340,387 bytes, SHA-256 `450c4781cdf1edf64e3d0a3cb7558333cdacb318386eec7991e68276b94acc9b`. [Original PNG](results/eit-b/P39.png).
![P39 eit-b](results/eit-b/P39.png)

**Visual assessment:** clearly defined large pixels, limited palette, seaside rooftops, lighthouse and single sailboat at dusk. B gives especially literal pixel-art aesthetic compared with A's fine dither.


- **eit-shared-siglip** — 194.85 seconds, seed 42, 50 steps, 396,995 bytes, SHA-256 `792234f46afd511facf9e68ba51230412b3d308e26068fe12b3c44e4445cd348`. [Original PNG](results/eit-shared-siglip/P39.png).
![P39 eit-shared-siglip](results/eit-shared-siglip/P39.png)

**Visual assessment:** strongly recognizable limited-palette pixel-art town at dusk, lighthouse, colorful roofs and single distant sailboat. Pixel edges somewhat softened but strong style match.


### P40 — clay render

**Exact input:** A playful claymation-style miniature of a small orange robot watering a green plant in a tiny blue pot, pastel studio background.

**Inspect:** clay look, orange robot, green plant, blue pot, watering interaction.

- **eit-a** — 157.06 seconds, seed 42, 50 steps, 311,992 bytes, SHA-256 `366ff54d5c5112ca0cd2f4c66d27ed2eaff5c832f433301e3ba0055038afb6c5`. [Original PNG](results/eit-a/P40.png).
![P40 eit-a](results/eit-a/P40.png)

**Visual assessment:** charming orange clay robot, green plant, blue pot, pastel studio and water directed into pot. Watering tool appears attached to the robot, but scene and interaction are clear.


- **eit-b** — 168.94 seconds, seed 42, 50 steps, 332,737 bytes, SHA-256 `5bae4938165adf68c90ec3bd41bb44a0bddcaf2697998f71a5e690a9b48b8f6d`. [Original PNG](results/eit-b/P40.png).
![P40 eit-b](results/eit-b/P40.png)

**Visual assessment:** playful orange clay robot, green plant, blue pot and pastel set. Water drips beside rather than into the pot, missing the central watering interaction. A depicts more coherent watering.


- **eit-shared-siglip** — 193.27 seconds, seed 42, 50 steps, 348,932 bytes, SHA-256 `13585f99c75e710d55a9226eb90ec54ba564f53169f90d893ca3b7496b879d1f`. [Original PNG](results/eit-shared-siglip/P40.png).
![P40 eit-shared-siglip](results/eit-shared-siglip/P40.png)

**Visual assessment:** miniature orange clay robot beside green plant in blue pot and pastel studio. Robot holds a curved spout or hose with an orange droplet, but water not visibly identifiable; interaction partial.


### P41 — isometric game art

**Exact input:** A clean isometric illustration of a tiny cafe with four visible tables, a counter, and potted plants, cutaway walls on a pale background.

**Inspect:** isometric cafe, four visible tables, counter, plants, cutaway walls.

- **eit-a** — 163.62 seconds, seed 42, 50 steps, 317,086 bytes, SHA-256 `31c84984922a9ea030ec2d308aa179b4f1551e879947404e2e83445cf3015048`. [Original PNG](results/eit-a/P41.png).
![P41 eit-a](results/eit-a/P41.png)

**Visual assessment:** clear isometric cutaway walls, pale background and potted plants. Five apparent tables instead of exactly four; no recognizable café counter. Count/scene-function failure.


- **eit-b** — 166.18 seconds, seed 42, 50 steps, 285,670 bytes, SHA-256 `0fdbc308e771feab77cb979521510df9d97205c449d4c6e191308f4ced4c76c7`. [Original PNG](results/eit-b/P41.png).
![P41 eit-b](results/eit-b/P41.png)

**Visual assessment:** isometric cafe/cutaway, plants and recognizable service counter; two main round tables with additional stools, not exactly four tables. B includes the cafe counter A omitted, but both fail count.


- **eit-shared-siglip** — 188.91 seconds, seed 42, 50 steps, 384,163 bytes, SHA-256 `f48809c5884d018a0ab59a9d0ff14fff08a81077d059108c9dfeadfc2fbd8775`. [Original PNG](results/eit-shared-siglip/P41.png).
![P41 eit-shared-siglip](results/eit-shared-siglip/P41.png)

**Visual assessment:** convincing isometric cafe cutaway, counter and plants; two visible tables rather than four. Exact count fails.


### P42 — line illustration

**Exact input:** A simple black ink botanical illustration of a fern leaf on white paper, fine engraved lines and clear negative space, no lettering.

**Inspect:** fern leaf, fine lines, black ink, white paper, no lettering.

- **eit-a** — 157.40 seconds, seed 42, 50 steps, 452,981 bytes, SHA-256 `589c3d4e5e03aca4cffe09b970f9fa51d60127bf50ae12819fb0a485455dcb00`. [Original PNG](results/eit-a/P42.png).
![P42 eit-a](results/eit-a/P42.png)

**Visual assessment:** fern-shaped black ink drawing on white paper with engraved-like leaf detail and clear negative space, no text. Top tip cropped slightly; otherwise matches.


- **eit-b** — 157.03 seconds, seed 42, 50 steps, 395,804 bytes, SHA-256 `3e188794b08d2661e5722864ebafa60aec39f63439d7c8002194f075fc84927e`. [Original PNG](results/eit-b/P42.png).
![P42 eit-b](results/eit-b/P42.png)

**Visual assessment:** detailed black fern illustration with fine engraving-like outlines on white textured paper, clean negative space and no text. Top tip clipped slightly; stronger fine linework than A.


- **eit-shared-siglip** — 191.14 seconds, seed 42, 50 steps, 434,455 bytes, SHA-256 `1b10951df003fa6abea2c632b45c567d72b47d8c8c8691a6be5dc926e2cb57d3`. [Original PNG](results/eit-shared-siglip/P42.png).
![P42 eit-shared-siglip](results/eit-shared-siglip/P42.png)

**Visual assessment:** centered finely textured black fern illustration on white paper, clear negative space and no lettering. Strong.


### P43 — glass and refraction

**Exact input:** A transparent glass of sparkling water with ice cubes and a thin lemon slice on a blue surface, sunlight passing through the glass, realistic caustic patterns.

**Inspect:** glass, ice cubes, lemon slice, blue surface, refraction.

- **eit-a** — 156.25 seconds, seed 42, 50 steps, 380,290 bytes, SHA-256 `1a2cb12bb8d7828479edcb5d69586389f8ec46c804a68cd205d0a8f7407496c5`. [Original PNG](results/eit-a/P43.png).
![P43 eit-a](results/eit-a/P43.png)

**Visual assessment:** transparent glass of sparkling water, multiple clear ice cubes, lemon slice, blue surface and bright patterned caustic-like reflections. Strong product/material rendering.


- **eit-b** — 164.27 seconds, seed 42, 50 steps, 379,424 bytes, SHA-256 `b2e7a22544b0174442494f56716f7a6f9968034da669302bc5961774ea8bfa36`. [Original PNG](results/eit-b/P43.png).
![P43 eit-b](results/eit-b/P43.png)

**Visual assessment:** sparkling water, ice, glass, lemon slice, blue surface and vivid light/refraction pattern. Extra half lemon on table; otherwise visually strong.


- **eit-shared-siglip** — 196.24 seconds, seed 42, 50 steps, 424,838 bytes, SHA-256 `6288fafba3939c366fd2a99c4b1a697eed06aa1c0d476daa96b4aa9f937deaee`. [Original PNG](results/eit-shared-siglip/P43.png).
![P43 eit-shared-siglip](results/eit-shared-siglip/P43.png)

**Visual assessment:** convincing glass of carbonated water, ice, thin lemon slice, blue fabric surface and bright reflected/refracted sunlight. Strong material/light adherence.


### P44 — metal fabric texture

**Exact input:** An elegant still life with a polished copper kettle, a folded emerald silk cloth and a dark wooden table, dramatic directional light, realistic material textures.

**Inspect:** copper kettle, emerald silk, wood table, directional light, distinct material textures.

- **eit-a** — 149.47 seconds, seed 42, 50 steps, 223,612 bytes, SHA-256 `56ea91c4a17a6a3e5b382a404d33f1cb1bd585d61db9ac17fb04d521a8269e0c`. [Original PNG](results/eit-a/P44.png).
![P44 eit-a](results/eit-a/P44.png)

**Visual assessment:** polished copper kettle, dark wood table, emerald fabric with silk-like specular folds and dramatic directional light. Distinct convincing material textures.


- **eit-b** — 166.17 seconds, seed 42, 50 steps, 239,140 bytes, SHA-256 `89a2bf1719ada1c0141872a11dabc699d63e11188fa1f25ef810ec19c49bc14a`. [Original PNG](results/eit-b/P44.png).
![P44 eit-b](results/eit-b/P44.png)

**Visual assessment:** copper kettle, emerald fabric with sheen, wooden table and dramatic warm directional light; realistic material contrasts. Handle geometry has an extra side loop but object remains recognizable.


- **eit-shared-siglip** — 190.77 seconds, seed 42, 50 steps, 311,604 bytes, SHA-256 `65720d5e870c8afdfb5166405195956293096938c53c0ca8d4ea4e97ce6f3a7f`. [Original PNG](results/eit-shared-siglip/P44.png).
![P44 eit-shared-siglip](results/eit-shared-siglip/P44.png)

**Visual assessment:** lustrous polished copper kettle, deep emerald cloth on dark wood, strong directional highlights and distinct grain/fabric texture. Cloth draped rather than neatly folded, but excellent materials.


### P45 — food arrangement

**Exact input:** A neatly presented sushi plate with exactly six salmon nigiri, a small mound of wasabi on the left, ginger on the right, overhead photograph.

**Inspect:** six nigiri, salmon, wasabi left, ginger right, overhead.

- **eit-a** — 141.97 seconds, seed 42, 50 steps, 381,158 bytes, SHA-256 `3fb4850b2fd607d75aed69e908399ccc95d2fce45e0fcb76d86a0f42956c7883`. [Original PNG](results/eit-a/P45.png).
![P45 eit-a](results/eit-a/P45.png)

**Visual assessment:** six salmon nigiri identifiable, overhead composition. Wasabi appears on right rather than left, and ginger at lower right looks like an unsliced root; spatial/food-detail error.


- **eit-b** — 168.56 seconds, seed 42, 50 steps, 380,942 bytes, SHA-256 `34ffaf88d4d34113f39472b56e2f13e74b38bf56ea51191110ae61e2cb3bd691`. [Original PNG](results/eit-b/P45.png).
![P45 eit-b](results/eit-b/P45.png)

**Visual assessment:** overhead sushi plate includes only a few salmon-topped pieces, two cucumber maki and a salmon slab over multiple rice blocks. Wasabi at lower center, ginger-like root outside plate on right. Not exactly six salmon nigiri. A had correct count but incorrect side; B fails count/type more clearly.


- **eit-shared-siglip** — 187.08 seconds, seed 42, 50 steps, 385,668 bytes, SHA-256 `4a0f17ef49d655a20ad6f8f16d30b325111a930738b0144deae6907b150b284b`. [Original PNG](results/eit-shared-siglip/P45.png).
![P45 eit-shared-siglip](results/eit-shared-siglip/P45.png)

**Visual assessment:** overhead plate with two salmon pieces and five cucumber rolls, green wasabi left and whole root on right instead of prepared ginger. Fails exact six salmon nigiri and ingredient representation.


### P46 — product packaging

**Exact input:** A premium matte white skincare tube standing beside a matching round jar on a pale pink pedestal, soft shadows, minimal product advertising, no text.

**Inspect:** white tube, round jar, pink pedestal, soft shadows, no text.

- **eit-a** — 140.54 seconds, seed 42, 50 steps, 248,809 bytes, SHA-256 `420ddc6fecabec24e9e7f9b9314a7ddc985fa2ae4a24d3f45f52a03cd6f07eee`. [Original PNG](results/eit-a/P46.png).
![P46 eit-a](results/eit-a/P46.png)

**Visual assessment:** matte white tube and round matching jar on pink pedestal, soft shadows, minimalist advertising composition, no visible text. Strong product adherence.


- **eit-b** — 169.36 seconds, seed 42, 50 steps, 211,109 bytes, SHA-256 `dab21b0352de482ba40583a43d562744b11d83d12653e8465911dc1a86423057`. [Original PNG](results/eit-b/P46.png).
![P46 eit-b](results/eit-b/P46.png)

**Visual assessment:** matching matte white tube and round jar, pink pedestal, soft lighting and no lettering. Excellent clean product mockup in both A/B.


- **eit-shared-siglip** — 194.07 seconds, seed 42, 50 steps, 261,402 bytes, SHA-256 `b1d090348d80cff674b2294ac258c1ac0e16ba4bec4020c36926f0dbbe86b696`. [Original PNG](results/eit-shared-siglip/P46.png).
![P46 eit-shared-siglip](results/eit-shared-siglip/P46.png)

**Visual assessment:** matte white tube and round white jar on pale pink cylindrical pedestal, soft directed shadows and no lettering. Strong product advertising composition, jar lid appears open/ambiguous.


### P47 — medical educational diagram

**Exact input:** A clean educational illustration of a human heart cross-section with red and blue vessels, arrows showing circulation, a white background, no labels.

**Inspect:** heart cross-section, red vessels, blue vessels, circulation arrows, no labels.

- **eit-a** — 145.68 seconds, seed 42, 50 steps, 189,180 bytes, SHA-256 `20ace100d81424b3ad4a1f1ccb8782d54ff6f02fef12396c3b3699b310c30f53`. [Original PNG](results/eit-a/P47.png).
![P47 eit-a](results/eit-a/P47.png)

**Visual assessment:** stylized red/blue heart with vessels on white, but not a reliable anatomical cross-section or circulation diagram. Unrequested pseudo-labels and arrows are present despite no-label constraint. Do not use as medical educational diagram.


- **eit-b** — 167.20 seconds, seed 42, 50 steps, 222,294 bytes, SHA-256 `f8f247cd7b109afb1356550b8fd555337ed7e6eee204b0aa4aeb803d494bdeb8`. [Original PNG](results/eit-b/P47.png).
![P47 eit-b](results/eit-b/P47.png)

**Visual assessment:** red/blue heart illustration and vessels on white, however anatomy/circulation details are unreliable and unnecessary pseudo-labels present. Both fail no-label/educational accuracy constraint.


- **eit-shared-siglip** — 196.92 seconds, seed 42, 50 steps, 305,338 bytes, SHA-256 `7371c09a566b61d06c0ea90205e685887e1d70e9ce080dcdd3b45bc7d4fd0e1f`. [Original PNG](results/eit-shared-siglip/P47.png).
![P47 eit-shared-siglip](results/eit-shared-siglip/P47.png)

**Visual assessment:** red/blue external heart-like silhouette and large directional arrows, not a recognizable internal cross-section; includes pseudo-labels despite no labels. Medically unreliable diagram, major failure.


### P48 — map diagram

**Exact input:** A simplified illustrated island map with a mountain in the north, a village in the south, a beach in the east and a winding river flowing from mountain to sea.

**Inspect:** island map, mountain north, village south, beach east, river to sea.

- **eit-a** — 154.92 seconds, seed 42, 50 steps, 394,344 bytes, SHA-256 `1fa74366fd34d914fe740c4b0d8b2ad69a4d6f4daec0195edde5cdb48217147c`. [Original PNG](results/eit-a/P48.png).
![P48 eit-a](results/eit-a/P48.png)

**Visual assessment:** recognizable simplified island, mountain above and village near middle/lower area; water channels and sandy strips present. East beach/south village positions and mountain-to-sea river are ambiguous; unrequested gibberish labels. Weak geographic relationship adherence.


- **eit-b** — 172.87 seconds, seed 42, 50 steps, 380,374 bytes, SHA-256 `3092bd8aef2716dc2e78189febc68406e27357fe2d8e4eb41f79f6d2ef601efa`. [Original PNG](results/eit-b/P48.png).
![P48 eit-b](results/eit-b/P48.png)

**Visual assessment:** island/mountain, settlements and beach-like strip recognizable, but villages scattered rather than south, river-like curves outside island and direction ambiguous. Unrequested gibberish lettering. Both map layouts fail strict geography.


- **eit-shared-siglip** — 195.80 seconds, seed 42, 50 steps, 392,979 bytes, SHA-256 `51d5dd364cf8bf9a61a2534901c4b0ec0b9789ba0a08cb020cbf4d82d8635d3f`. [Original PNG](results/eit-shared-siglip/P48.png).
![P48 eit-shared-siglip](results/eit-shared-siglip/P48.png)

**Visual assessment:** illustrated island with mountain toward upper-left, southern village and winding river reaching sea on right; broad beach primarily west, river begins away from mountain and pseudo-labels appear. Partial directional/river accuracy, not reliable map.


### P49 — complex composition

**Exact input:** A bustling train platform with a red suitcase in the foreground, a woman in a yellow coat reading a book on a bench, a blue train in the background.

**Inspect:** red suitcase foreground, yellow coat, book, bench, blue train background.

- **eit-a** — 150.13 seconds, seed 42, 50 steps, 399,435 bytes, SHA-256 `3eb0ad15182aec76cbadc64cec3591598a9f3def63be00a4b8d24ceef334a10f`. [Original PNG](results/eit-a/P49.png).
![P49 eit-a](results/eit-a/P49.png)

**Visual assessment:** red suitcase foreground, woman in yellow coat reading a book on bench, blue train and other travelers in background. Strong scene and color binding.


- **eit-b** — 173.67 seconds, seed 42, 50 steps, 399,192 bytes, SHA-256 `170935b806a692b9ca68b640d7fdd6045174cba0069e85c86fefff04c2e4ab0b`. [Original PNG](results/eit-b/P49.png).
![P49 eit-b](results/eit-b/P49.png)

**Visual assessment:** busy platform, foreground red suitcase, seated woman in yellow coat reading and blue train behind. Matches the composition and color bindings as well as A.


- **eit-shared-siglip** — 222.75 seconds, seed 42, 50 steps, 399,482 bytes, SHA-256 `b5f84f5f2ed45a39b1ae374886552228c0755c751c32d13819b5442e97342cb1`. [Original PNG](results/eit-shared-siglip/P49.png).
![P49 eit-shared-siglip](results/eit-shared-siglip/P49.png)

**Visual assessment:** red suitcase foreground, woman in yellow coat reading a book on bench, blue passenger train behind and busy platform. Clear binding and placement; strong.


### P50 — surreal composition

**Exact input:** A surreal realistic photograph of a giant translucent jellyfish floating above a small desert town at twilight, stars visible, warm windows contrasted with cool blue light.

**Inspect:** giant jellyfish, desert town, twilight stars, warm windows, cool blue glow.

- **eit-a** — 153.31 seconds, seed 42, 50 steps, 314,050 bytes, SHA-256 `e327d723f69f6a895655f89ca0d71b37835c3cb8e78658fc86428083bb1d7a1c`. [Original PNG](results/eit-a/P50.png).
![P50 eit-a](results/eit-a/P50.png)

**Visual assessment:** giant translucent glowing blue jellyfish above small desert town, starry twilight, warm windows and cool blue light. Strong surreal concept and atmospheric contrast.


- **eit-b** — 172.92 seconds, seed 42, 50 steps, 276,503 bytes, SHA-256 `bb30c7541f0c22b19f13d8b34ae0f0fb37aa10f29116263b6cd237e9131ca2d4`. [Original PNG](results/eit-b/P50.png).
![P50 eit-b](results/eit-b/P50.png)

**Visual assessment:** giant translucent glowing blue jellyfish over small desert town, starry twilight and amber windows. Excellent surreal atmosphere and visual contrast as A.


- **eit-shared-siglip** — 207.13 seconds, seed 42, 50 steps, 320,627 bytes, SHA-256 `560e76deab33f37eafea5c975be25dbcceabb15be41edff8f4a4ed6f01b236e9`. [Original PNG](results/eit-shared-siglip/P50.png).
![P50 eit-shared-siglip](results/eit-shared-siglip/P50.png)

**Visual assessment:** enormous translucent glowing blue jellyfish suspended above small dark desert town, stars and warm orange windows. Strong surreal scene with rich contrast.


### S01 — class-conditional

**Exact input:** ImageNet class ID 277: red fox

**Inspect:** Class red fox recognizable.

- **sit-256-480ep** — 53.53 seconds, seed 42, 50 steps, 100,580 bytes, SHA-256 `65b78a5d2494b6feaa7a428d9b26dad86ab11c5e9d6d84d192b6a3423a9931a8`. [Original PNG](results/sit-256-480ep/S01.png).
![S01 sit-256-480ep](results/sit-256-480ep/S01.png)

**Visual assessment:** fox in snow facing camera over shoulder, recognizable red fur and bushy tail. Clearer facial class cue than 80ep; tiny pseudo-watermark top border. Strict official EMA298 CRC records, BF16 compact 1,366,654,587B SHA25d37cc72c5c0f5b57fa9b3a4a1f28a5a80deddf0c54a32486580276f9a67f15; same matched 256 VAE and parameters, Euler50 CFG1.5.


- **sit-256-800ep** — 7.76 seconds, seed 42, 50 steps, 101,109 bytes, SHA-256 `f3f8465f7b8c66071b68e6cb3e0a90a2872dd45ba8c25d1c5a67b5d0293995b4`. [Original PNG](results/sit-256-800ep/S01.png).
![S01 sit-256-800ep](results/sit-256-800ep/S01.png)

**Visual assessment:** recognizable snowy side profile, washed colors.


- **sit-256-80ep** — 50.19 seconds, seed 42, 50 steps, 99,950 bytes, SHA-256 `d2e99763d95abda36946b1277552429f293e50b4d3224ce42d94e7b383569770`. [Original PNG](results/sit-256-80ep/S01.png).
![S01 sit-256-80ep](results/sit-256-80ep/S01.png)

**Visual assessment:** recognizable pale reddish fox seated in snow, side/back view, soft texture and snowy woodland. True class-only output, not the corresponding text prompt. 50.19s native 256×256. Exact official EMA 298 CRC32-verified tensors, compact BF16 SHA d7ce5e1efe3fe97ee2abac69d817f37e6d367c8fa06f1a2eef33719f5dbb1eb3; exact decoder-finetuned VAE SHA fce3025c7c675d0682f9713081853fc9ce8ea7174ce59547032795a9e9e67890 and matching stats strictly verified. Actual parameter counts prior 683,279,392 + VAE 69,836,067 = 753,115,459. 50-step local Euler CFG1.5 [.2,.7], no weak autoguidance. Not official 250-step SDE gFID.


- **sit-512-400ep** — 7.67 seconds, seed 42, 50 steps, 489,925 bytes, SHA-256 `ceec792adb81eb57a6f912d6d38fc5d8b447289e3ded53a1d7a726f37555e54d`. [Original PNG](results/sit-512-400ep/S01.png).
![S01 sit-512-400ep](results/sit-512-400ep/S01.png)

**Visual assessment:** detailed close-up, muzzle cropped.


- **sit-512-80ep** — 7.34 seconds, seed 42, 50 steps, 488,832 bytes, SHA-256 `853284c4ad52e511551c67f6e3682ed7a5eab741fa2ba16eef0a929de5967606`. [Original PNG](results/sit-512-80ep/S01.png).
![S01 sit-512-80ep](results/sit-512-80ep/S01.png)

**Visual assessment:** detailed face looking down.


### S02 — class-conditional

**Exact input:** ImageNet class ID 281: tabby

**Inspect:** Class tabby recognizable.

- **sit-256-480ep** — 44.04 seconds, seed 42, 50 steps, 113,454 bytes, SHA-256 `f9e1d9d1cf1fa46e112561fc2b356eb509355a69fd3ed51925d7b20260085a0e`. [Original PNG](results/sit-256-480ep/S02.png).
![S02 sit-256-480ep](results/sit-256-480ep/S02.png)

**Visual assessment:** striped gray tabby sitting indoors, clearer eyes and fur markings than 80ep; recognizable.


- **sit-256-800ep** — 1.60 seconds, seed 42, 50 steps, 123,203 bytes, SHA-256 `90fbb9c4b1cfb6a77a2a3c8e707d5b457f919c25d208cf1ae9078fea876cb548`. [Original PNG](results/sit-256-800ep/S02.png).
![S02 sit-256-800ep](results/sit-256-800ep/S02.png)

**Visual assessment:** full seated striped cat, visible eyes.


- **sit-256-80ep** — 60.65 seconds, seed 42, 50 steps, 108,678 bytes, SHA-256 `a82d792c146010876d778ad65adf6447dba99bda24da4f24cf2c85f7c3ce9b92`. [Original PNG](results/sit-256-80ep/S02.png).
![S02 sit-256-80ep](results/sit-256-80ep/S02.png)

**Visual assessment:** recognizable gray striped tabby cat sitting indoors, soft/lower-resolution fur, greenish reflective eyes.


- **sit-512-400ep** — 7.03 seconds, seed 42, 50 steps, 549,505 bytes, SHA-256 `f6f3869518e647a0647839888e7101cccfd6b2fe5f479cf309e2fa7bac98fa90`. [Original PNG](results/sit-512-400ep/S02.png).
![S02 sit-512-400ep](results/sit-512-400ep/S02.png)

**Visual assessment:** close-up closed eyes with clearer fur.


- **sit-512-80ep** — 6.71 seconds, seed 42, 50 steps, 555,529 bytes, SHA-256 `6da9b00fc1a538810e93795f47aa50bd3343ed515032ab437bc84324656202b1`. [Original PNG](results/sit-512-80ep/S02.png).
![S02 sit-512-80ep](results/sit-512-80ep/S02.png)

**Visual assessment:** close-up closed eyes.


### S03 — class-conditional

**Exact input:** ImageNet class ID 207: golden retriever

**Inspect:** Class golden retriever recognizable.

- **sit-256-480ep** — 44.47 seconds, seed 42, 50 steps, 102,708 bytes, SHA-256 `06084a5eb999b81af19c0b7caf4fbad37fa2ce0e4b7fd9817dc9e2f2dd969f37`. [Original PNG](results/sit-256-480ep/S03.png).
![S03 sit-256-480ep](results/sit-256-480ep/S03.png)

**Visual assessment:** recognizably golden long-haired dog from the side/back; face hidden, breed cue mostly coat.


- **sit-256-800ep** — 1.59 seconds, seed 42, 50 steps, 92,860 bytes, SHA-256 `18b5e46effe3bece651c6e75d8f909273a76f5951bcd841a43ef5310cbb36760`. [Original PNG](results/sit-256-800ep/S03.png).
![S03 sit-256-800ep](results/sit-256-800ep/S03.png)

**Visual assessment:** back-facing head.


- **sit-256-80ep** — 44.48 seconds, seed 42, 50 steps, 97,670 bytes, SHA-256 `8b69c55259bf025d234a005f56a727f26e08858a83afa1c5dd09a7405093f93e`. [Original PNG](results/sit-256-80ep/S03.png).
![S03 sit-256-80ep](results/sit-256-80ep/S03.png)

**Visual assessment:** recognizable broadly golden long-haired retriever-like dog facing away; face unavailable for precise breed confirmation.


- **sit-512-400ep** — 7.09 seconds, seed 42, 50 steps, 507,065 bytes, SHA-256 `43d6b898cac6dcab2d730795702b3c579f39acbee7ad80abd0e5d3515e777653`. [Original PNG](results/sit-512-400ep/S03.png).
![S03 sit-512-400ep](results/sit-512-400ep/S03.png)

**Visual assessment:** clear expressive portrait.


- **sit-512-80ep** — 6.77 seconds, seed 42, 50 steps, 513,209 bytes, SHA-256 `634a4b77132ab5b265cdc9261e42b46092e860c42063ea348cef66f80a66383a`. [Original PNG](results/sit-512-80ep/S03.png).
![S03 sit-512-80ep](results/sit-512-80ep/S03.png)

**Visual assessment:** clear portrait.


### S04 — class-conditional

**Exact input:** ImageNet class ID 388: giant panda

**Inspect:** Class giant panda recognizable.

- **sit-256-480ep** — 37.57 seconds, seed 42, 50 steps, 132,988 bytes, SHA-256 `21de3dfa96b4d92f58f9487294cfea8596f9e9c0861b94698fed73d09244756b`. [Original PNG](results/sit-256-480ep/S04.png).
![S04 sit-256-480ep](results/sit-256-480ep/S04.png)

**Visual assessment:** two recognizable black-white pandas climbing tree; clear class.


- **sit-256-800ep** — 1.56 seconds, seed 42, 50 steps, 125,304 bytes, SHA-256 `f6ae5dccbd43025769865cde81a0fee5c0d8aa52b4c9f873f0a862f29574e45e`. [Original PNG](results/sit-256-800ep/S04.png).
![S04 sit-256-800ep](results/sit-256-800ep/S04.png)

**Visual assessment:** recognizable seated panda.


- **sit-256-80ep** — 48.05 seconds, seed 42, 50 steps, 125,214 bytes, SHA-256 `5e35aca75f83da9db3b90e8a41f275b5820936c122830221a782fc3364ea8098`. [Original PNG](results/sit-256-80ep/S04.png).
![S04 sit-256-80ep](results/sit-256-80ep/S04.png)

**Visual assessment:** recognizable black-white giant panda climbing a tree in enclosure, second pale animal/body sliver foreground.


- **sit-512-400ep** — 7.15 seconds, seed 42, 50 steps, 488,389 bytes, SHA-256 `a670e85fdc609dd2730dcb0b2ae4cfc1bc755e58e1da772ac70a1fba53321664`. [Original PNG](results/sit-512-400ep/S04.png).
![S04 sit-512-400ep](results/sit-512-400ep/S04.png)

**Visual assessment:** coherent panda grasping bamboo.


- **sit-512-80ep** — 6.82 seconds, seed 42, 50 steps, 455,892 bytes, SHA-256 `287ec5ad1c381485db8221ff72e838060100cf44e7f5f88c977e7df5bbbe5dc7`. [Original PNG](results/sit-512-80ep/S04.png).
![S04 sit-512-80ep](results/sit-512-80ep/S04.png)

**Visual assessment:** two paw/face structures slightly odd.


### S05 — class-conditional

**Exact input:** ImageNet class ID 417: balloon

**Inspect:** Class balloon recognizable.

- **sit-256-480ep** — 38.32 seconds, seed 42, 50 steps, 91,242 bytes, SHA-256 `367a71e65ac0188b726cc7d88634194ba1faaffb977c931118653192e12ea35d`. [Original PNG](results/sit-256-480ep/S05.png).
![S05 sit-256-480ep](results/sit-256-480ep/S05.png)

**Visual assessment:** multiple colorful hot-air balloon envelopes, recognizable even folded foreground.


- **sit-256-800ep** — 1.58 seconds, seed 42, 50 steps, 84,413 bytes, SHA-256 `a469ab8936a6fe24509a8040197a58f032bd7651c123e97a960062e72cbc5171`. [Original PNG](results/sit-256-800ep/S05.png).
![S05 sit-256-800ep](results/sit-256-800ep/S05.png)

**Visual assessment:** several hot-air balloons.


- **sit-256-80ep** — 53.05 seconds, seed 42, 50 steps, 89,974 bytes, SHA-256 `4117e898062143654c856126d22c15092cfa886ab6af660cf7ab8a60c6ecd7a2`. [Original PNG](results/sit-256-80ep/S05.png).
![S05 sit-256-80ep](results/sit-256-80ep/S05.png)

**Visual assessment:** overlapping blue/white partially inflated hot-air balloons; recognizable balloon class.


- **sit-512-400ep** — 7.27 seconds, seed 42, 50 steps, 392,361 bytes, SHA-256 `abbdc9297d0f4eb9ffd2927773540dd032f8c4861740f49a531cde095facbdc1`. [Original PNG](results/sit-512-400ep/S05.png).
![S05 sit-512-400ep](results/sit-512-400ep/S05.png)

**Visual assessment:** coherent balloon and cleaner basket.


- **sit-512-80ep** — 6.94 seconds, seed 42, 50 steps, 381,208 bytes, SHA-256 `48618a506abc7548d002a9bfe6cd8becb1f393c7b7130f8e30b120b64711474d`. [Original PNG](results/sit-512-80ep/S05.png).
![S05 sit-512-80ep](results/sit-512-80ep/S05.png)

**Visual assessment:** detailed navy-yellow balloon with busy basket.


### S06 — class-conditional

**Exact input:** ImageNet class ID 470: candle

**Inspect:** Class candle recognizable.

- **sit-256-480ep** — 43.74 seconds, seed 42, 50 steps, 71,695 bytes, SHA-256 `0662820e657db020fa16139a568fb2520ee5a235777ad52bd810a63887b64cd8`. [Original PNG](results/sit-256-480ep/S06.png).
![S06 sit-256-480ep](results/sit-256-480ep/S06.png)

**Visual assessment:** two blue candles, one clearly illuminated flame, pseudo-watermark fragments.


- **sit-256-800ep** — 1.57 seconds, seed 42, 50 steps, 72,270 bytes, SHA-256 `f415a0f83e9947b4e2de9c388613641a3463d17e9356f9a6d894aafe5e1d4471`. [Original PNG](results/sit-256-800ep/S06.png).
![S06 sit-256-800ep](results/sit-256-800ep/S06.png)

**Visual assessment:** two blue candles with pseudo-text.


- **sit-256-80ep** — 37.58 seconds, seed 42, 50 steps, 73,360 bytes, SHA-256 `3a745e6b1f77206a1e8cd1eee87c47953649919f55bf5bec38f27552f5a4e518`. [Original PNG](results/sit-256-80ep/S06.png).
![S06 sit-256-80ep](results/sit-256-80ep/S06.png)

**Visual assessment:** two blue pillar candles, one clearly lit; recognizable even with unreadable surface lettering.


- **sit-512-400ep** — 7.36 seconds, seed 42, 50 steps, 339,096 bytes, SHA-256 `2e325fe4314fdb214256ade347bca459a8c9be03bc65bcaa13137232d2f73f68`. [Original PNG](results/sit-512-400ep/S06.png).
![S06 sit-512-400ep](results/sit-512-400ep/S06.png)

**Visual assessment:** light/flame fused to wax top.


- **sit-512-80ep** — 7.01 seconds, seed 42, 50 steps, 380,480 bytes, SHA-256 `956b5f76190ebd01d2c232d654eb41e7ec3b5907ecdd3ff897a728164c8619d1`. [Original PNG](results/sit-512-80ep/S06.png).
![S06 sit-512-80ep](results/sit-512-80ep/S06.png)

**Visual assessment:** tall flame and melted top.


### S07 — class-conditional

**Exact input:** ImageNet class ID 483: castle

**Inspect:** Class castle recognizable.

- **sit-256-480ep** — 41.04 seconds, seed 42, 50 steps, 127,777 bytes, SHA-256 `3fc851841b2530cf1a16f0872c04301fd4fe9e0a066858fa12e68389e3980cb0`. [Original PNG](results/sit-256-480ep/S07.png).
![S07 sit-256-480ep](results/sit-256-480ep/S07.png)

**Visual assessment:** believable weathered stone fortress with battlements, gray cloudy sky.


- **sit-256-800ep** — 1.57 seconds, seed 42, 50 steps, 130,508 bytes, SHA-256 `4367955e4c7e1bb8b7cbf3b35a9ba05df565daefbdf9f36ba2ddb9cba7b97863`. [Original PNG](results/sit-256-800ep/S07.png).
![S07 sit-256-800ep](results/sit-256-800ep/S07.png)

**Visual assessment:** stone fortress.


- **sit-256-80ep** — 47.51 seconds, seed 42, 50 steps, 127,929 bytes, SHA-256 `4139bd2039dafba93efb1a1b7d1c79485326ca004482bfc71b96b7d83520b728`. [Original PNG](results/sit-256-80ep/S07.png).
![S07 sit-256-80ep](results/sit-256-80ep/S07.png)

**Visual assessment:** recognizable historic gray stone castle/fortification, ruin-like walls, blue sky.


- **sit-512-400ep** — 7.39 seconds, seed 42, 50 steps, 518,977 bytes, SHA-256 `e4eab73c4f12844b1466a76f567109f4636368a09160609a75f54be2e08e9295`. [Original PNG](results/sit-512-400ep/S07.png).
![S07 sit-512-400ep](results/sit-512-400ep/S07.png)

**Visual assessment:** grayscale fortress/turret.


- **sit-512-80ep** — 6.99 seconds, seed 42, 50 steps, 543,922 bytes, SHA-256 `e0d104f5f5c1ed4cb87c29811c98f801e4631bb5057c23c16839afff5b27cd09`. [Original PNG](results/sit-512-80ep/S07.png).
![S07 sit-512-80ep](results/sit-512-80ep/S07.png)

**Visual assessment:** identifiable turreted castle, good colors.


### S08 — class-conditional

**Exact input:** ImageNet class ID 559: folding chair

**Inspect:** Class folding chair recognizable.

- **sit-256-480ep** — 34.32 seconds, seed 42, 50 steps, 79,323 bytes, SHA-256 `efffa24adcb060f3a2c667f1190212dfcfb88723eef2e2eb751c0cfcb413b908`. [Original PNG](results/sit-256-480ep/S08.png).
![S08 sit-256-480ep](results/sit-256-480ep/S08.png)

**Visual assessment:** two blue folding chairs, recognizable though pseudo-writing across seats.


- **sit-256-800ep** — 1.59 seconds, seed 42, 50 steps, 81,579 bytes, SHA-256 `2368dea19f2db63003fa87d33f5f6cc613388f603950fd342d36d5d0eca0d478`. [Original PNG](results/sit-256-800ep/S08.png).
![S08 sit-256-800ep](results/sit-256-800ep/S08.png)

**Visual assessment:** blue chairs with pseudo-watermark.


- **sit-256-80ep** — 50.29 seconds, seed 42, 50 steps, 82,058 bytes, SHA-256 `1598e0c32bfa85e67732148ee19fb1fd75ce7db2d08a754c79998c0820ea860e`. [Original PNG](results/sit-256-80ep/S08.png).
![S08 sit-256-80ep](results/sit-256-80ep/S08.png)

**Visual assessment:** two blue fabric folding chairs with metal cross frames, recognizable.


- **sit-512-400ep** — 7.55 seconds, seed 42, 50 steps, 429,126 bytes, SHA-256 `cbb2b3607a0ffbf9702662b445f2d3ceee829fc3559f599d75dbfcf2f0266793`. [Original PNG](results/sit-512-400ep/S08.png).
![S08 sit-512-400ep](results/sit-512-400ep/S08.png)

**Visual assessment:** black folding chair with angular structure.


- **sit-512-80ep** — 7.09 seconds, seed 42, 50 steps, 349,225 bytes, SHA-256 `0877b100c8a6a8de4d326e841a4410c03cdb204282fcccc436748c035ad3a868`. [Original PNG](results/sit-512-80ep/S08.png).
![S08 sit-512-80ep](results/sit-512-80ep/S08.png)

**Visual assessment:** black folding chairs, crossed legs.


### S09 — class-conditional

**Exact input:** ImageNet class ID 671: mountain bike

**Inspect:** Class mountain bike recognizable.

- **sit-256-480ep** — 32.90 seconds, seed 42, 50 steps, 125,529 bytes, SHA-256 `b4d1908d07fd7f93024fd5f5909f33b0737bf398e6e94dbb17984c6427f27538`. [Original PNG](results/sit-256-480ep/S09.png).
![S09 sit-256-480ep](results/sit-256-480ep/S09.png)

**Visual assessment:** multiple cyclists and bikes in rocky snowy outdoor scene, recognizable; small foreground details soft.


- **sit-256-800ep** — 1.62 seconds, seed 42, 50 steps, 113,407 bytes, SHA-256 `add293b4f8fe3cb9669fd144650077f542e3427b19f488f26fdcd63cfd3854ed`. [Original PNG](results/sit-256-800ep/S09.png).
![S09 sit-256-800ep](results/sit-256-800ep/S09.png)

**Visual assessment:** cyclists from far, believable environment.


- **sit-256-80ep** — 55.34 seconds, seed 42, 50 steps, 120,185 bytes, SHA-256 `9869cf35ff42b41110a5b75d4ff47532b5b60e6937ab5858bcf4cfd1ce372fbc`. [Original PNG](results/sit-256-80ep/S09.png).
![S09 sit-256-80ep](results/sit-256-80ep/S09.png)

**Visual assessment:** multiple cyclists and mountain bikes traversing rugged dusty trail, recognizable class; distant anatomy soft.


- **sit-512-400ep** — 7.63 seconds, seed 42, 50 steps, 488,488 bytes, SHA-256 `47a4f74700fcaa0283c6c9f80c81b12a94fc401a87c68f7a2f672506e86fbae3`. [Original PNG](results/sit-512-400ep/S09.png).
![S09 sit-512-400ep](results/sit-512-400ep/S09.png)

**Visual assessment:** close-up cyclist recognizable, bike partial.


- **sit-512-80ep** — 7.11 seconds, seed 42, 50 steps, 408,671 bytes, SHA-256 `878e05cdbf934609fe6b8ab1d7de158ea072e78813def69e20174a8b89b019b2`. [Original PNG](results/sit-512-80ep/S09.png).
![S09 sit-512-80ep](results/sit-512-80ep/S09.png)

**Visual assessment:** skewed rider and bicycle.


### S10 — class-conditional

**Exact input:** ImageNet class ID 724: pirate

**Inspect:** Class pirate recognizable.

- **sit-256-480ep** — 38.25 seconds, seed 42, 50 steps, 95,608 bytes, SHA-256 `25bf3f8c2f55ecb0f634b23fd8a64446ef26e965106f62a5cf18f6de0095a829`. [Original PNG](results/sit-256-480ep/S10.png).
![S10 sit-256-480ep](results/sit-256-480ep/S10.png)

**Visual assessment:** historic wooden sailing ship with masts and rigging; matches ImageNet pirate-ship class.


- **sit-256-800ep** — 1.59 seconds, seed 42, 50 steps, 88,150 bytes, SHA-256 `614d59e4e395283f8062c8866bac8ed7d0755598ba448cc789978eb9fb8e34d8`. [Original PNG](results/sit-256-800ep/S10.png).
![S10 sit-256-800ep](results/sit-256-800ep/S10.png)

**Visual assessment:** ship in hazy harbor, class indirect.


- **sit-256-80ep** — 31.98 seconds, seed 42, 50 steps, 95,960 bytes, SHA-256 `9d7b6ed7489c8bd3b1c8f37053c7d9e5ca4c6cfbf4ff7abbc9b871c2b4f9e0fe`. [Original PNG](results/sit-256-80ep/S10.png).
![S10 sit-256-80ep](results/sit-256-80ep/S10.png)

**Visual assessment:** wooden sailing ship with rigging and masts, appropriate ImageNet pirate/pirate ship concept; no clear person.


- **sit-512-400ep** — 7.64 seconds, seed 42, 50 steps, 436,974 bytes, SHA-256 `229cae7fe4cd24e12ed9d5050467b8b494a5b8b3c5e396bd7fb507575ac99346`. [Original PNG](results/sit-512-400ep/S10.png).
![S10 sit-512-400ep](results/sit-512-400ep/S10.png)

**Visual assessment:** monochrome sailing ship.


- **sit-512-80ep** — 7.17 seconds, seed 42, 50 steps, 432,818 bytes, SHA-256 `fb5b4273ecb3c2366d82083376d101b682e726fdb85c07e785351a369407111e`. [Original PNG](results/sit-512-80ep/S10.png).
![S10 sit-512-80ep](results/sit-512-80ep/S10.png)

**Visual assessment:** monochrome sailing ship with pirate cues.


### S11 — class-conditional

**Exact input:** ImageNet class ID 948: Granny Smith

**Inspect:** Class Granny Smith recognizable.

- **sit-256-480ep** — 37.47 seconds, seed 42, 50 steps, 73,098 bytes, SHA-256 `fc0b761c196ff1c590ccb2a2235d0397cd5b787cee868ec0ab6d7878a99e0c6c`. [Original PNG](results/sit-256-480ep/S11.png).
![S11 sit-256-480ep](results/sit-256-480ep/S11.png)

**Visual assessment:** green apples recognizable, strong shape/color, fake watermark across apples.


- **sit-256-800ep** — 1.58 seconds, seed 42, 50 steps, 73,405 bytes, SHA-256 `3a48d665aa90880a794397d4fe6d7d4a48ae2c93af3412997982763e87c88dba`. [Original PNG](results/sit-256-800ep/S11.png).
![S11 sit-256-800ep](results/sit-256-800ep/S11.png)

**Visual assessment:** two green apples with false text.


- **sit-256-80ep** — 42.06 seconds, seed 42, 50 steps, 79,431 bytes, SHA-256 `d00b7b498210e83ee99dd01488687c69720d9f9490990c29f093808c170ce108`. [Original PNG](results/sit-256-80ep/S11.png).
![S11 sit-256-80ep](results/sit-256-80ep/S11.png)

**Visual assessment:** two distinctly green apples on white plate; surface has stray red glyph-like texture, cultivar visually plausible but not independently identifiable.


- **sit-512-400ep** — 7.46 seconds, seed 42, 50 steps, 464,804 bytes, SHA-256 `e3db2d23b2efd34a59652dc1e0ccc7237262758f89236f08cb9be454260c920c`. [Original PNG](results/sit-512-400ep/S11.png).
![S11 sit-512-400ep](results/sit-512-400ep/S11.png)

**Visual assessment:** macro green apple, odd stem hole.


- **sit-512-80ep** — 7.22 seconds, seed 42, 50 steps, 426,034 bytes, SHA-256 `777006e3a1379fb23c3406d73c9268041eca6072ba9d52a17d2b7546dfb7a812`. [Original PNG](results/sit-512-80ep/S11.png).
![S11 sit-512-80ep](results/sit-512-80ep/S11.png)

**Visual assessment:** macro green apple.


### S12 — class-conditional

**Exact input:** ImageNet class ID 954: banana

**Inspect:** Class banana recognizable.

- **sit-256-480ep** — 42.38 seconds, seed 42, 50 steps, 82,360 bytes, SHA-256 `1112a7e2cb9150d8bb66dfb95225e169e835a03c715b8cb98901c1772409e7a9`. [Original PNG](results/sit-256-480ep/S12.png).
![S12 sit-256-480ep](results/sit-256-480ep/S12.png)

**Visual assessment:** speckled bananas on plate, recognizable form but nearly monochrome.


- **sit-256-800ep** — 1.59 seconds, seed 42, 50 steps, 81,779 bytes, SHA-256 `6998c447b11077934dff587a93b9da64f2bf5a0c1cfa7a721814a90b36df3219`. [Original PNG](results/sit-256-800ep/S12.png).
![S12 sit-256-800ep](results/sit-256-800ep/S12.png)

**Visual assessment:** pale banana with false text.


- **sit-256-80ep** — 33.97 seconds, seed 42, 50 steps, 90,351 bytes, SHA-256 `ad1cd123787abd3fe6495f2c3af97ff8922c24abdbc23c87a15940481e18d3d6`. [Original PNG](results/sit-256-80ep/S12.png).
![S12 sit-256-80ep](results/sit-256-80ep/S12.png)

**Visual assessment:** spotted yellow bananas on plate, recognizable, one unusually broad/short.


- **sit-512-400ep** — 7.42 seconds, seed 42, 50 steps, 399,324 bytes, SHA-256 `2f62aee142cc7afaae8c91af04e4180693aea300c2f84364d0240f464527b518`. [Original PNG](results/sit-512-400ep/S12.png).
![S12 sit-512-400ep](results/sit-512-400ep/S12.png)

**Visual assessment:** extreme close-up yellow-green fruit.


- **sit-512-80ep** — 7.32 seconds, seed 42, 50 steps, 400,081 bytes, SHA-256 `68c43b21efb12e540c88a72b1b99ea25ca936efe1d952d53de1a468f5b3e7d43`. [Original PNG](results/sit-512-80ep/S12.png).
![S12 sit-512-80ep](results/sit-512-80ep/S12.png)

**Visual assessment:** green banana bunch clear.


### S13 — class-conditional

**Exact input:** ImageNet class ID 7: cock

**Inspect:** Class cock recognizable.

- **sit-256-480ep** — 33.49 seconds, seed 42, 50 steps, 120,936 bytes, SHA-256 `34b64a8849528432e4c510371be44aa8ae5d5428f11ca81c6efd80350e026109`. [Original PNG](results/sit-256-480ep/S13.png).
![S13 sit-256-480ep](results/sit-256-480ep/S13.png)

**Visual assessment:** clear rooster, red comb, plumage and recognizable profile.


- **sit-256-800ep** — 1.58 seconds, seed 42, 50 steps, 119,794 bytes, SHA-256 `17a3f9fb63fa8f4c9a60f078ec62ba2f421b6bac408f0ddfaef6006997170fff`. [Original PNG](results/sit-256-800ep/S13.png).
![S13 sit-256-800ep](results/sit-256-800ep/S13.png)

**Visual assessment:** full rooster body.


- **sit-256-80ep** — 43.31 seconds, seed 42, 50 steps, 119,061 bytes, SHA-256 `98db692947db6baa3aaf94eb334f15a2a840d0e254207d823b97f6723969d3be`. [Original PNG](results/sit-256-80ep/S13.png).
![S13 sit-256-80ep](results/sit-256-80ep/S13.png)

**Visual assessment:** clear rooster with red comb/wattle, blue-black tail feathers, recognizable.


- **sit-512-400ep** — 7.32 seconds, seed 42, 50 steps, 519,472 bytes, SHA-256 `606ecda19af32aff134363b2f0e0178fef35752157feee90a5b036c2c9fe0a1a`. [Original PNG](results/sit-512-400ep/S13.png).
![S13 sit-512-400ep](results/sit-512-400ep/S13.png)

**Visual assessment:** sharp rooster close-up.


- **sit-512-80ep** — 7.36 seconds, seed 42, 50 steps, 504,549 bytes, SHA-256 `be381fe9b416798503f4cef23eb443d04a56906ef02a379671fff2d545ccef47`. [Original PNG](results/sit-512-80ep/S13.png).
![S13 sit-512-80ep](results/sit-512-80ep/S13.png)

**Visual assessment:** colorful rooster close-up.


### S14 — class-conditional

**Exact input:** ImageNet class ID 14: indigo bunting

**Inspect:** Class indigo bunting recognizable.

- **sit-256-480ep** — 39.90 seconds, seed 42, 50 steps, 103,776 bytes, SHA-256 `1d66788cf0265fb2738bb11b33abf0d7121970f7bbd61021ce59c1e078ec43ea`. [Original PNG](results/sit-256-480ep/S14.png).
![S14 sit-256-480ep](results/sit-256-480ep/S14.png)

**Visual assessment:** blue bird perched among leaves, recognizable broad class; exact species unclear at 256px.


- **sit-256-800ep** — 1.61 seconds, seed 42, 50 steps, 107,158 bytes, SHA-256 `e53c84cee55bb2158f87393554630c515f1fbe2fb64b299b17ef6b5f0c159667`. [Original PNG](results/sit-256-800ep/S14.png).
![S14 sit-256-800ep](results/sit-256-800ep/S14.png)

**Visual assessment:** blue bird partially obscured.


- **sit-256-80ep** — 35.58 seconds, seed 42, 50 steps, 106,027 bytes, SHA-256 `360d3402f9d0eba8ce9db907eadda4d6ea7117a552e63a449541ed4c6d06b710`. [Original PNG](results/sit-256-80ep/S14.png).
![S14 sit-256-80ep](results/sit-256-80ep/S14.png)

**Visual assessment:** small blue bird perched on a branch, plausible class but head/face partially obscured and blurry; exact bird species uncertain.


- **sit-512-400ep** — 7.32 seconds, seed 42, 50 steps, 455,811 bytes, SHA-256 `338dbd2e6be60f0e10084e7e3d6b9ae9c01fe7d7798a5efa2ba5f22734a44f99`. [Original PNG](results/sit-512-400ep/S14.png).
![S14 sit-512-400ep](results/sit-512-400ep/S14.png)

**Visual assessment:** crisp blue bird with stable perch.


- **sit-512-80ep** — 7.48 seconds, seed 42, 50 steps, 436,682 bytes, SHA-256 `b19c99af6886aee2763af614f2c10b9129f9f07a570f52b6937ed66d0dfbff63`. [Original PNG](results/sit-512-80ep/S14.png).
![S14 sit-512-80ep](results/sit-512-80ep/S14.png)

**Visual assessment:** vivid blue bird.


### S15 — class-conditional

**Exact input:** ImageNet class ID 21: kite

**Inspect:** Class kite recognizable.

- **sit-256-480ep** — 42.57 seconds, seed 42, 50 steps, 67,382 bytes, SHA-256 `c4a490287139038883eb134885c60e02141e1d9ea9b5113e772a9e2dba66b119`. [Original PNG](results/sit-256-480ep/S15.png).
![S15 sit-256-480ep](results/sit-256-480ep/S15.png)

**Visual assessment:** bird of prey flying with outstretched wings, recognizable broad class; exact species uncertain.


- **sit-256-800ep** — 1.66 seconds, seed 42, 50 steps, 67,844 bytes, SHA-256 `2b66f03567c51877b99d5cf8967d60018498219ab9cad1caa44de99293b34fa9`. [Original PNG](results/sit-256-800ep/S15.png).
![S15 sit-256-800ep](results/sit-256-800ep/S15.png)

**Visual assessment:** recognizable flying raptor.


- **sit-256-80ep** — 45.11 seconds, seed 42, 50 steps, 72,464 bytes, SHA-256 `6900c9af02a8ba3beb01bc49368ef7bc911ff54a6ce970da0a05507f5d13c854`. [Original PNG](results/sit-256-80ep/S15.png).
![S15 sit-256-80ep](results/sit-256-80ep/S15.png)

**Visual assessment:** raptor in flight with long wings and slightly forked tail, plausible kite; species distinction uncertain.


- **sit-512-400ep** — 7.30 seconds, seed 42, 50 steps, 412,248 bytes, SHA-256 `e1360ab3c8a8a9440554276fb0cc7fefca3d12f15ca877d904258042754a0ec4`. [Original PNG](results/sit-512-400ep/S15.png).
![S15 sit-512-400ep](results/sit-512-400ep/S15.png)

**Visual assessment:** detailed perched raptor.


- **sit-512-80ep** — 7.59 seconds, seed 42, 50 steps, 401,961 bytes, SHA-256 `66a7b7e90cc9559b68acfb018fd0e925f63c864daa2ba09ca1a29e6a61c09b4d`. [Original PNG](results/sit-512-80ep/S15.png).
![S15 sit-512-80ep](results/sit-512-80ep/S15.png)

**Visual assessment:** perched raptor.


### S16 — class-conditional

**Exact input:** ImageNet class ID 30: bullfrog

**Inspect:** Class bullfrog recognizable.

- **sit-256-480ep** — 58.17 seconds, seed 42, 50 steps, 116,084 bytes, SHA-256 `6976d42333c44b7e8f0a85e3cfc353b02f4b7e315260a7e7844d725427f96207`. [Original PNG](results/sit-256-480ep/S16.png).
![S16 sit-256-480ep](results/sit-256-480ep/S16.png)

**Visual assessment:** recognizable frog close-up with plausible mottled skin.


- **sit-256-800ep** — 1.60 seconds, seed 42, 50 steps, 119,901 bytes, SHA-256 `6bcc73dd498e0ba86183712e9c042ba2d7eea0a45093f4d2092adf59826d606e`. [Original PNG](results/sit-256-800ep/S16.png).
![S16 sit-256-800ep](results/sit-256-800ep/S16.png)

**Visual assessment:** recognizable side view.


- **sit-256-80ep** — 44.95 seconds, seed 42, 50 steps, 123,844 bytes, SHA-256 `b0c166209fff8508252ea733e37b4616421988ace6126a9c688cd0be8635580d`. [Original PNG](results/sit-256-80ep/S16.png).
![S16 sit-256-80ep](results/sit-256-80ep/S16.png)

**Visual assessment:** large frog with prominent eye and crouched body, recognizable frog; species not certain.


- **sit-512-400ep** — 7.27 seconds, seed 42, 50 steps, 531,506 bytes, SHA-256 `801e361af629c8a2f8b864c6d06956c3fbaa33454428c169b24da93093f59e11`. [Original PNG](results/sit-512-400ep/S16.png).
![S16 sit-512-400ep](results/sit-512-400ep/S16.png)

**Visual assessment:** plausible frog with odd eyes/mouth.


- **sit-512-80ep** — 7.57 seconds, seed 42, 50 steps, 519,204 bytes, SHA-256 `be587b5ad6c6f776fdab3f70d27eb317c79c769a01cbdc3d2724c5c2a8e45785`. [Original PNG](results/sit-512-80ep/S16.png).
![S16 sit-512-80ep](results/sit-512-80ep/S16.png)

**Visual assessment:** heavily cropped frontal frog-like shape.


### S17 — class-conditional

**Exact input:** ImageNet class ID 47: African chameleon

**Inspect:** Class African chameleon recognizable.

- **sit-256-480ep** — 48.52 seconds, seed 42, 50 steps, 111,922 bytes, SHA-256 `dd5b0b4df8a653b1b5463bc2d125dd3f4815c3b8d827b353f57be5dcedb8d44c`. [Original PNG](results/sit-256-480ep/S17.png).
![S17 sit-256-480ep](results/sit-256-480ep/S17.png)

**Visual assessment:** green lizard on branch, plausible chameleon shape, precise species unverified.


- **sit-256-800ep** — 1.60 seconds, seed 42, 50 steps, 105,653 bytes, SHA-256 `814193df48ce495115250419322c4058779c30ffa4a46d0802043ef3ef97aa7c`. [Original PNG](results/sit-256-800ep/S17.png).
![S17 sit-256-800ep](results/sit-256-800ep/S17.png)

**Visual assessment:** identifiable pale chameleon.


- **sit-256-80ep** — 51.00 seconds, seed 42, 50 steps, 99,051 bytes, SHA-256 `3399bd1f0d1a08b6df459afba80d8b9d260e9a68a8e09fc113f9ad75ba8b6d53`. [Original PNG](results/sit-256-80ep/S17.png).
![S17 sit-256-80ep](results/sit-256-80ep/S17.png)

**Visual assessment:** pale green chameleon-like reptile with curled grasping limb and bulging eye, species identification uncertain.


- **sit-512-400ep** — 7.31 seconds, seed 42, 50 steps, 461,306 bytes, SHA-256 `62da37324505d518bf70eba380ea78f10b43b102df2ade1b91311fb131cb4a0c`. [Original PNG](results/sit-512-400ep/S17.png).
![S17 sit-512-400ep](results/sit-512-400ep/S17.png)

**Visual assessment:** coherent green chameleon closeup.


- **sit-512-80ep** — 7.49 seconds, seed 42, 50 steps, 498,722 bytes, SHA-256 `02b2a1f2325fdf8622998ba6de612ed432f3513eb8feb95df3b34e4fa7e1c9a0`. [Original PNG](results/sit-512-80ep/S17.png).
![S17 sit-512-80ep](results/sit-512-80ep/S17.png)

**Visual assessment:** green textured face.


### S18 — class-conditional

**Exact input:** ImageNet class ID 62: rock python

**Inspect:** Class rock python recognizable.

- **sit-256-480ep** — 35.23 seconds, seed 42, 50 steps, 146,026 bytes, SHA-256 `93e4874c081346460a6cfcc8fcde57ee73e536032547b5df29d6ddef85a3b550`. [Original PNG](results/sit-256-480ep/S18.png).
![S18 sit-256-480ep](results/sit-256-480ep/S18.png)

**Visual assessment:** coiled gray patterned snake on rocks, recognizably python-like; exact species uncertain.


- **sit-256-800ep** — 1.61 seconds, seed 42, 50 steps, 151,687 bytes, SHA-256 `49999c649344895cdff379b95ff60fe191cedeaa0fb70b2f7ce151e888102de6`. [Original PNG](results/sit-256-800ep/S18.png).
![S18 sit-256-800ep](results/sit-256-800ep/S18.png)

**Visual assessment:** visibly coiled snake.


- **sit-256-80ep** — 52.65 seconds, seed 42, 50 steps, 131,221 bytes, SHA-256 `66cd5afe467db3b02180e747fa0833753feebbb87b73982659940fe63e95488c`. [Original PNG](results/sit-256-80ep/S18.png).
![S18 sit-256-80ep](results/sit-256-80ep/S18.png)

**Visual assessment:** coiled gray patterned snake, identifiable as snake/python-like; exact rock python species uncertain.


- **sit-512-400ep** — 7.37 seconds, seed 42, 50 steps, 434,336 bytes, SHA-256 `962bfa29f79df0a96d56fd22192c5c17b1fbd5392ddef53af7067eaf6f2a22a6`. [Original PNG](results/sit-512-400ep/S18.png).
![S18 sit-512-400ep](results/sit-512-400ep/S18.png)

**Visual assessment:** close-up patterned coils, low clarity.


- **sit-512-80ep** — 7.41 seconds, seed 42, 50 steps, 485,093 bytes, SHA-256 `d5e37a4283610ec37584b7005b4aeb531422499574b5ec947fece7a4ee60d227`. [Original PNG](results/sit-512-80ep/S18.png).
![S18 sit-512-80ep](results/sit-512-80ep/S18.png)

**Visual assessment:** close-up patterned coils, low clarity.


### S19 — class-conditional

**Exact input:** ImageNet class ID 77: wolf spider

**Inspect:** Class wolf spider recognizable.

- **sit-256-480ep** — 37.63 seconds, seed 42, 50 steps, 97,344 bytes, SHA-256 `f54b671094658928dcaf34e45c563f60ea358b63fc16fbd2a82d4097beae54bc`. [Original PNG](results/sit-256-480ep/S19.png).
![S19 sit-256-480ep](results/sit-256-480ep/S19.png)

**Visual assessment:** brown spider on light surface; exact species unclear.


- **sit-256-800ep** — 1.60 seconds, seed 42, 50 steps, 88,951 bytes, SHA-256 `1f031c1c1b69d97ba186601f637bb5156274a826d8ace304f5d3b8c04455ead1`. [Original PNG](results/sit-256-800ep/S19.png).
![S19 sit-256-800ep](results/sit-256-800ep/S19.png)

**Visual assessment:** tiny spider on white field.


- **sit-256-80ep** — 37.22 seconds, seed 42, 50 steps, 95,085 bytes, SHA-256 `77627861bedc14c23f7f0109846eee4832e506b8c6adbcf1b3bc9e3486e2ddc9`. [Original PNG](results/sit-256-80ep/S19.png).
![S19 sit-256-80ep](results/sit-256-80ep/S19.png)

**Visual assessment:** brown spider on pale textured ground with several extended legs; unmistakably spider, wolf-spider species uncertain.


- **sit-512-400ep** — 7.43 seconds, seed 42, 50 steps, 468,039 bytes, SHA-256 `e9c764b343a965e308b904cb207fc93a49dc232541057663986905543b64e4db`. [Original PNG](results/sit-512-400ep/S19.png).
![S19 sit-512-400ep](results/sit-512-400ep/S19.png)

**Visual assessment:** strong detailed macro, visible eyes.


- **sit-512-80ep** — 7.35 seconds, seed 42, 50 steps, 469,925 bytes, SHA-256 `10d6bcc0568f348b8fe5f169e83cf4f9914a665b8bb80c1e4aecadd31713453d`. [Original PNG](results/sit-512-80ep/S19.png).
![S19 sit-512-80ep](results/sit-512-80ep/S19.png)

**Visual assessment:** detailed macro, central eyes.


### S20 — class-conditional

**Exact input:** ImageNet class ID 88: macaw

**Inspect:** Class macaw recognizable.

- **sit-256-480ep** — 41.40 seconds, seed 42, 50 steps, 112,524 bytes, SHA-256 `905b7032d65b6b2d4104a45c4e814f047ad29ed8bf79a48a8e1e87eb27eae37a`. [Original PNG](results/sit-256-480ep/S20.png).
![S20 sit-256-480ep](results/sit-256-480ep/S20.png)

**Visual assessment:** blue/yellow macaw-like plumage; head buried/cropped, weaker class confirmation.


- **sit-256-800ep** — 1.60 seconds, seed 42, 50 steps, 111,747 bytes, SHA-256 `bc1d0f3c7bbb16b990b70ab622b4c2df9e94f4ba7f9c7a09d4a840ce3632c8f2`. [Original PNG](results/sit-256-800ep/S20.png).
![S20 sit-256-800ep](results/sit-256-800ep/S20.png)

**Visual assessment:** colorful feathered side/back pose.


- **sit-256-80ep** — 34.26 seconds, seed 42, 50 steps, 111,013 bytes, SHA-256 `99f8a9c97b2b9577eb08bfcaf14036f3ec6907ce1c6a1eefd1fbb5a1f3408434`. [Original PNG](results/sit-256-80ep/S20.png).
![S20 sit-256-80ep](results/sit-256-80ep/S20.png)

**Visual assessment:** close cropped bright blue parrot plumage; head hidden, no clear beak, therefore macaw class only weakly identifiable.


- **sit-512-400ep** — 7.44 seconds, seed 42, 50 steps, 502,386 bytes, SHA-256 `abb7e65d3b4816944ffed8eb0ffd484d3c6d8e5f2b6c3078ef4c2baaed37a6ab`. [Original PNG](results/sit-512-400ep/S20.png).
![S20 sit-512-400ep](results/sit-512-400ep/S20.png)

**Visual assessment:** crisp green macaw-like parrot head.


- **sit-512-80ep** — 7.29 seconds, seed 42, 50 steps, 507,519 bytes, SHA-256 `9bb9df2c6c1212e1f7075a6cbf674c5aa1f60e311b9d464bcbabb600e3f65914`. [Original PNG](results/sit-512-80ep/S20.png).
![S20 sit-512-80ep](results/sit-512-80ep/S20.png)

**Visual assessment:** green parrot head.


### S21 — class-conditional

**Exact input:** ImageNet class ID 99: goose

**Inspect:** Class goose recognizable.

- Pending actual inference; no image artificially supplied.

### S22 — class-conditional

**Exact input:** ImageNet class ID 112: conch

**Inspect:** Class conch recognizable.

- Pending actual inference; no image artificially supplied.

### S23 — class-conditional

**Exact input:** ImageNet class ID 130: flamingo

**Inspect:** Class flamingo recognizable.

- Pending actual inference; no image artificially supplied.

### S24 — class-conditional

**Exact input:** ImageNet class ID 144: pelican

**Inspect:** Class pelican recognizable.

- Pending actual inference; no image artificially supplied.

### S25 — class-conditional

**Exact input:** ImageNet class ID 151: Chihuahua

**Inspect:** Class Chihuahua recognizable.

- Pending actual inference; no image artificially supplied.

### S26 — class-conditional

**Exact input:** ImageNet class ID 167: English foxhound

**Inspect:** Class English foxhound recognizable.

- Pending actual inference; no image artificially supplied.

### S27 — class-conditional

**Exact input:** ImageNet class ID 180: American Staffordshire terrier

**Inspect:** Class American Staffordshire terrier recognizable.

- Pending actual inference; no image artificially supplied.

### S28 — class-conditional

**Exact input:** ImageNet class ID 200: Tibetan terrier

**Inspect:** Class Tibetan terrier recognizable.

- Pending actual inference; no image artificially supplied.

### S29 — class-conditional

**Exact input:** ImageNet class ID 226: briard

**Inspect:** Class briard recognizable.

- Pending actual inference; no image artificially supplied.

### S30 — class-conditional

**Exact input:** ImageNet class ID 245: French bulldog

**Inspect:** Class French bulldog recognizable.

- Pending actual inference; no image artificially supplied.

### S31 — class-conditional

**Exact input:** ImageNet class ID 260: chow

**Inspect:** Class chow recognizable.

- Pending actual inference; no image artificially supplied.

### S32 — class-conditional

**Exact input:** ImageNet class ID 290: jaguar

**Inspect:** Class jaguar recognizable.

- Pending actual inference; no image artificially supplied.

### S33 — class-conditional

**Exact input:** ImageNet class ID 310: ant

**Inspect:** Class ant recognizable.

- Pending actual inference; no image artificially supplied.

### S34 — class-conditional

**Exact input:** ImageNet class ID 332: Angora

**Inspect:** Class Angora recognizable.

- Pending actual inference; no image artificially supplied.

### S35 — class-conditional

**Exact input:** ImageNet class ID 350: ibex

**Inspect:** Class ibex recognizable.

- Pending actual inference; no image artificially supplied.

### S36 — class-conditional

**Exact input:** ImageNet class ID 366: gorilla

**Inspect:** Class gorilla recognizable.

- Pending actual inference; no image artificially supplied.

### S37 — class-conditional

**Exact input:** ImageNet class ID 396: lionfish

**Inspect:** Class lionfish recognizable.

- Pending actual inference; no image artificially supplied.

### S38 — class-conditional

**Exact input:** ImageNet class ID 404: airliner

**Inspect:** Class airliner recognizable.

- Pending actual inference; no image artificially supplied.

### S39 — class-conditional

**Exact input:** ImageNet class ID 437: beacon

**Inspect:** Class beacon recognizable.

- Pending actual inference; no image artificially supplied.

### S40 — class-conditional

**Exact input:** ImageNet class ID 455: bottlecap

**Inspect:** Class bottlecap recognizable.

- Pending actual inference; no image artificially supplied.

### S41 — class-conditional

**Exact input:** ImageNet class ID 500: cliff dwelling

**Inspect:** Class cliff dwelling recognizable.

- Pending actual inference; no image artificially supplied.

### S42 — class-conditional

**Exact input:** ImageNet class ID 534: dishwasher

**Inspect:** Class dishwasher recognizable.

- Pending actual inference; no image artificially supplied.

### S43 — class-conditional

**Exact input:** ImageNet class ID 579: grand piano

**Inspect:** Class grand piano recognizable.

- Pending actual inference; no image artificially supplied.

### S44 — class-conditional

**Exact input:** ImageNet class ID 620: laptop

**Inspect:** Class laptop recognizable.

- Pending actual inference; no image artificially supplied.

### S45 — class-conditional

**Exact input:** ImageNet class ID 650: microphone

**Inspect:** Class microphone recognizable.

- Pending actual inference; no image artificially supplied.

### S46 — class-conditional

**Exact input:** ImageNet class ID 682: obelisk

**Inspect:** Class obelisk recognizable.

- Pending actual inference; no image artificially supplied.

### S47 — class-conditional

**Exact input:** ImageNet class ID 720: pill bottle

**Inspect:** Class pill bottle recognizable.

- Pending actual inference; no image artificially supplied.

### S48 — class-conditional

**Exact input:** ImageNet class ID 804: soap dispenser

**Inspect:** Class soap dispenser recognizable.

- Pending actual inference; no image artificially supplied.

### S49 — class-conditional

**Exact input:** ImageNet class ID 867: trailer truck

**Inspect:** Class trailer truck recognizable.

- Pending actual inference; no image artificially supplied.

### S50 — class-conditional

**Exact input:** ImageNet class ID 940: spaghetti squash

**Inspect:** Class spaghetti squash recognizable.

- Pending actual inference; no image artificially supplied.


## Limitations

This is a fixed-prompt qualitative and latency benchmark; it is not the official GenEval/DPG detector-driven suite. Automated prompt-adherence and human visual judgments must be separately labeled. Exact generated outputs will be appended as completed.

## Visual observations

- **EiT A / P01:** red fox, snow, golden backlighting and detailed fur are clearly visible. Depth of field is realistic; background is a conifer-like forest but pine species cannot be confirmed from blurred trunks. The result is visually coherent, with a natural fox face and no obvious extra limbs. Subject occupies center and fills frame. Four criteria clear, one uncertain. This is a qualitative visual inspection, not MOS or official GenEval.
- **EiT A / P02:** exactly three red apples and two green pears visible, correct colors and composition. Overlapping but each fruit individually identifiable. Strong counting case.
- **EiT A / P03:** clean 3D style and blue cube at left, but yellow object is a cube rather than a sphere, red cone sits on that yellow cube rather than the blue one, and green object is a sphere rather than a cylinder. Major attribute-binding and spatial failure.
- **EiT A / P04:** woman in teal sweater smiling, both hands around one mug, visible window light and coherent facial features. Hands plausible at this scale.
- **EiT A / P05:** blue sign, white border and clear sky correct, but lettering is unintelligible pseudo-text rather than OPEN TODAY. Exact typography failed.
- **EiT A / P06:** stone lighthouse, rocky ocean cliff, stormy night and waves; warm lights visible but no clearly projected lantern beam cutting through mist. Partial adherence.
- **EiT A / P07:** whimsical watercolor texture, giant mushrooms, two warm cottages and path; all major requested elements present.
- **EiT A / P08:** coherent living room, large windows, cream sofa, dark coffee table and olive-like tree in terracotta pot, close to prompt. Exact wood species not visually verifiable.
- **EiT A / P09:** yellow bicycle, blue bench, black dog, rainy city all present. The red umbrella is floating above the bicycle, while the person in the background has a blue umbrella. Relation/attribute binding failed despite strong appearance.
- **EiT A / P10:** overhead ramen bowl, two egg halves, noodles, shiitake-like mushrooms, small green scallion pieces and black chopsticks on the right. One egg has a strange red outer edge; otherwise requested layout is good.
- **EiT A / P11:** clear reflective perfume bottle, silver cap, black veined marble, exactly one pink rose, convincing specular reflections and no visible lettering. Strong product photograph.
- **EiT A / P12:** ocean bottom, two clouds, mountain right and visible rain. Upward arrow exists but does not clearly originate at ocean; downward arrow not clear. Both requested labels are gibberish. Technical diagram is not accurate enough for educational use.
- **EiT A / P13:** sharply rendered kingfisher, recognizable blue/orange plumage, river and branch, coherent bird anatomy. No small fish visible in its beak, despite explicit instruction.
- **EiT A / P14:** one ladybug and detailed dew droplets in a convincing macro/shallow-focus scene. It sits closer to the middle than the edge; the petal is leaf-like and its rose identity is uncertain.
- **EiT A / P15:** excellent neon reflections, rainy alley/night mood and umbrellas. More than two people are visible; signs contain stylized pseudo-text rather than clearly legible Japanese. Tokyo identity not independently verifiable.
- **EiT A / P16:** stalls with abundant red tomatoes and leafy greens, many shoppers and daylight market atmosphere; coherent documentary-style composition. Background faces are small and less reliable than foreground.
- **EiT A / P17:** elderly man with silver hair, round spectacles, thoughtful expression, neutral textured backdrop and believable side light. Facial features and wrinkles are convincing; overlapping hands look somewhat stylized.
- **EiT A / P18:** blue dress, outstretched arms, dance studio and mirror on left. The reflected arms are lowered while the real subject's arms are extended; reflection and balance pose are physically inconsistent, and feet are clipped at lower frame.
- **EiT A / P19:** yellow origami shape, wooden table, one plausible child-size hand and colored paper pieces. Only one hand is visible, crane silhouette is ambiguous, and three nearby full sheets are not present.
- **EiT A / P20:** three fully visible blue mugs plus orange far right; partial cropped blue handle at far left suggests an extra off-frame mug. Does not meet requirement of exactly four visible blue mugs with every handle visible. Strong color and product lighting, failed strict count/composition.
- **EiT A / P21:** green book, red apple atop it and blue vase behind it are correct; yellow pencil is at the lower-right edge but extends across the front. An unrequested yellow apple appears at right. Mostly correct relation, addition error.
- **EiT A / P22:** exact two-cat scene, white cat on left with red collar, black cat on right with blue collar, plain background. Strong attribute binding on this simpler prompt.
- **EiT A / P23:** one empty plate and fork at left, no food or knife, but an expressly forbidden white cup appears at upper left. Negative constraint failed.
- **EiT A / P24:** correct yellow background, bold black centered typography, but pseudo-lettering does not read MAKE IT SIMPLE. Exact text failed.
- **EiT A / P25:** red lantern and traditional wood-front shop, white sign with black character-like marks. The sign contains several extra symbols and is not exactly 茶馆. Failed bilingual text constraint.
- **EiT A / P26:** white café sign on wooden wall with dark navy marks, but not readable Devanagari नमस्ते; extra ornamentation and many pseudo-Latin letters. Exact Hindi failed.
- **EiT A / P27:** blue poster with white border and white marks, but symbols resemble malformed East Asian characters, not the requested Bengali স্বাগতম. Exact Bengali failed.
- **EiT A / P28:** alarm clock, green digital segments, bedside table and dim bedroom are present. Display has malformed digits (appears like 03:353) rather than exact 07:45. Numeric text rendering failed.
- **EiT A / P29:** book cover, green forest illustration, centered layout and neutral background are correct, but title is gibberish and exact author line missing. Typography failed.
- **EiT A / P30:** symmetrical white marble corridor, repeated arches, centered vanishing point and soft light are convincing. Floor has a checkered/diamond mosaic in the foreground rather than a perfectly regular checkerboard. Mostly strong architecture.
- **EiT A / P31:** warm cozy night reading corner, green armchair, bookshelf and rain visible on large window. Lamp is on a table, not a floor lamp. Strong atmosphere, one object-type error.
- **EiT A / P32:** contemporary glass house, lake, timber deck, recognizable birches, overcast sky and coherent mirror reflection. Strong architectural and material adherence.
- **EiT A / P33:** dramatic snowy alpine peaks, winding turquoise river, golden autumn woodland and mist, with strong depth. All requested visual elements present.
- **EiT A / P34:** top-down curved green plantation rows and winding pale path, clean graphic aerial composition. Foliage strongly resembles trimmed plantation crops, although tea species isn't verifiable from above.
- **EiT A / P35:** sleek silver train, futuristic platform, huge curved glazed/mesh roof, violet sky with distant planet, and small travelers. Strong cinematic scale and adherence.
- **EiT A / P36:** painted floating island, oversized antique library/bookshelves, waterfall pouring into clouds and warm floating lanterns. Detailed, readable fantasy composition.
- **EiT A / P37:** sepia oil-painting harbor, wooden sailboats, stone buildings and period-style merchants, pale morning sky. Era is plausible aesthetically, not historically verified.
- **EiT A / P38:** original anime-style rooftop violinist, flowing red scarf, city skyline and warm sunset. Strong expressive linework; some instrument/hand details simplified rather than physically precise.
- **EiT A / P39:** colorful pixel-art seaside town, lighthouse, red rooftops, dusk and one visible small sailboat. Clear pixel/dither aesthetic and excellent composition.
- **EiT A / P40:** charming orange clay robot, green plant, blue pot, pastel studio and water directed into pot. Watering tool appears attached to the robot, but scene and interaction are clear.
- **EiT A / P41:** clear isometric cutaway walls, pale background and potted plants. Five apparent tables instead of exactly four; no recognizable café counter. Count/scene-function failure.
- **EiT A / P42:** fern-shaped black ink drawing on white paper with engraved-like leaf detail and clear negative space, no text. Top tip cropped slightly; otherwise matches.
- **EiT A / P43:** transparent glass of sparkling water, multiple clear ice cubes, lemon slice, blue surface and bright patterned caustic-like reflections. Strong product/material rendering.
- **EiT A / P44:** polished copper kettle, dark wood table, emerald fabric with silk-like specular folds and dramatic directional light. Distinct convincing material textures.
- **EiT A / P45:** six salmon nigiri identifiable, overhead composition. Wasabi appears on right rather than left, and ginger at lower right looks like an unsliced root; spatial/food-detail error.
- **EiT A / P46:** matte white tube and round matching jar on pink pedestal, soft shadows, minimalist advertising composition, no visible text. Strong product adherence.
- **EiT A / P47:** stylized red/blue heart with vessels on white, but not a reliable anatomical cross-section or circulation diagram. Unrequested pseudo-labels and arrows are present despite no-label constraint. Do not use as medical educational diagram.
- **EiT A / P48:** recognizable simplified island, mountain above and village near middle/lower area; water channels and sandy strips present. East beach/south village positions and mountain-to-sea river are ambiguous; unrequested gibberish labels. Weak geographic relationship adherence.
- **EiT A / P49:** red suitcase foreground, woman in yellow coat reading a book on bench, blue train and other travelers in background. Strong scene and color binding.
- **EiT A / P50:** giant translucent glowing blue jellyfish above small desert town, starry twilight, warm windows and cool blue light. Strong surreal concept and atmospheric contrast.

### EiT A completed: 50 originals
- Manual qualitative prompt-adherence classification: 21/50 strong, 15/50 partial, 14/50 major failures. Full criteria were not evaluated by an independent human panel; counts are this visual review, not official GenEval. Exact requested text/digits failed all eight text-bearing cases (P05, P12, P24–P29). See `results/eit-a/review-summary.json` for IDs.
- Actual total generation 7,456.02 seconds (2h 4m 16s) excluding model load/download; median 149.64 seconds, mean149.12 seconds, range125.48–187.21 seconds; peak process RSS4437.46 MiB. Total encoding8.00s, denoising7270.32s, VAE decode/save177.71s. Synthesis native512×512, exact publisher EMA extracted, BF16 CPU.
- **EiT B / P01:** red fox centered in snow with detailed fur, striking golden sunrise and visible circular sun through a soft-focus wooded background. Strong realism; exact pine species uncertain as in A. P01 took 135.84 seconds vs A174.84 seconds (individual CPU timings, not overall speed ranking).
- **EiT B / P02:** two red apples and two green pears, clean studio composition; missing third apple. A correctly generated all five fruits, B strict count failed.
- **EiT B / P03:** blue cube left, red cone on a yellow/green cube at right; sphere and cylinder absent. Major spatial/shape/attribute-binding failure, as with A.
- **EiT B / P04:** editorial adult woman smiling in teal sweater at wooden desk, two hands holding one ceramic mug, soft window light and realistic face/hands. Matches major requested features much like A.
- **EiT B / P05:** blue road sign, white border, clear sky; pseudo-lettering does not read OPEN TODAY. Both A and B fail exact English typography.
- **EiT B / P06:** rocky offshore cliff, stone lighthouse, stormy sky, mist and breaking waves, warm lantern glow; no distinct projected light beam. Similar partial adherence to A.
- **EiT B / P07:** lovely soft watercolor paper texture, giant mushrooms, warm cottages and winding path; more than two cottages visible, unlike A's two clear cottages. Count constraint failed.
- **EiT B / P08:** big windows, cream sofa and dark coffee table correct, olive-like tree behind sofa. Terracotta pot for tree not visible (small terracotta bowl on table instead). Partial object relation; A better matched the visible potted-tree request.
- **EiT B / P09:** yellow bicycle, blue bench, black dog and rainy street correctly present; background person carries the red umbrella as requested. Better relation adherence than A, where red umbrella floated above the bicycle.
- **EiT B / P10:** overhead bowl with noodles, two clear soft-boiled egg halves, mushrooms and black chopsticks at right. Scallion pieces not clearly visible. Egg appearance cleaner than A's oddly colored rim, but ingredient omission.
- **EiT B / P11:** convincing transparent perfume bottle and silver cap, one pink rose, polished black marble and reflections, no visible lettering. Strong product image comparable to A.
- **EiT B / P12:** ocean, clouds, mountain, rain and blue arrows, but mountain is central, some arrows are misdirected, labels are gibberish. Both A and B fail the educational diagram/text requirement.
- **EiT B / P13:** realistic blue/orange kingfisher on a branch over a river, detailed feathers and soft forest backdrop. Fish absent from beak, as with A.
- **EiT B / P14:** unmistakable red rose with dewy petals, one small ladybug near petal edge, warm light and very shallow focus. Stronger adherence than A's leaf-like petal and central ladybug.
- **EiT B / P15:** rainy neon alley at night, vivid puddle reflections and umbrellas; at least four umbrella figures, not exactly two. Sign lettering is not clearly valid Japanese. Strong atmosphere but count fails.
- **EiT B / P16:** crowded daytime open-air market with clear tomatoes, leafy greens, market awnings and shoppers. Natural documentary layout; background faces are small and less reliable.
- **EiT B / P17:** close-up elderly man with silver hair, round glasses, thoughtful expression and neutral warm textured background. Convincing facial detail and directional lighting; both A and B strong.
- **EiT B / P18:** studio, pale blue dress, outstretched arms and mirror left present, but figure has three visible leg-like extensions (one down and two lateral), physically impossible pose, and mirror lacks coherent reflection. Severe anatomy failure; A's reflection also failed but did not have this obvious extra leg.
- **EiT B / P19:** two child-size hands near yellow folded paper on a wooden table, three colored folded objects nearby. Hands are not actually folding the object and the yellow shape is star-like rather than a clear crane; partial action/object adherence.
- **EiT B / P20:** three visible blue mugs and orange at right, first and last edges cropped. Fourth blue mug not visible; handles not all visible. Both variants failed requested count/framing.
- **EiT B / P21:** green book with red apple on top, yellow pencil to the right/front, blue vase behind; no extraneous apple. Better adherence than A, which added a yellow fruit.
- **EiT B / P22:** exact pair of two cats, white on left with red collar and black on right with blue collar. Both variants pass this simpler attribute-binding test.
- **EiT B / P23:** empty white plate and fork on left, no food or knife; a glass/drinking vessel appears upper-right despite no cup constraint. Both variants add an unrequested vessel (A a mug, B a glass).
- **EiT B / P24:** bold centered black typography on yellow, but pseudo-letters resemble EBILH FIRRE rather than MAKE IT SIMPLE. Both variants fail exact English text.
- **EiT B / P25:** red lantern and traditional tea-shop-like wood interior; black character-like writing on lantern instead of white sign. Not exactly 茶馆. Both variants fail requested Chinese text, B also misses sign material/location.
- **EiT B / P26:** white hanging sign, wood wall and navy lettering present; pseudo-Latin text rather than Devanagari नमस्ते. Exact Hindi failed.
- **EiT B / P27:** blue poster and white border/marks correct, but symbols are pseudo East-Asian shapes rather than Bengali স্বাগতম; exact Bengali failed.
- **EiT B / P28:** digital alarm clock by bed, green segments and dim light, but display resembles malformed 08:30 plus extra marks rather than 07:45. Neither A nor B passes the exact numeric request.
- **EiT B / P29:** minimalist book cover and green forest artwork, centered typography. Title pseudo-text and no exact MAYA SEN author line. Both variants fail.
- **EiT B / P30:** symmetrical white marble hallway and repeating arches, central vanishing point, soft daylight. Checkered floor shows warped/diamond-like irregularities near foreground; mostly strong architecture, as A.
- **EiT B / P31:** green armchair, shelves, rainy dark window and warm lamp create cozy reading nook. Lamp appears table-mounted beside chair instead of floor lamp; same object-type issue as A.
- **EiT B / P32:** glass lakeside house, deck, birches, overcast sky and strong coherent reflections. Architecture and materials render convincingly in both A/B.
- **EiT B / P33:** turquoise winding alpine river, snowy rocky peaks, autumn-gold forest and distant mist; strong photorealistic landscape like A.
- **EiT B / P34:** aerial view of vivid green curved plantation terraces and winding paths. Some extra branching paths rather than one narrow path; plant species not verifiable from aerial image. Overall strong composition.
- **EiT B / P35:** cinematic silver train in a huge curved glass-like structure, violet planetary sky and small travelers; coherent dramatic science-fiction scale. Both A/B strong.
- **EiT B / P36:** painterly floating island with ornate book-lined library, waterfalls, illuminated lanterns and amber clouds. Strong fantasy adherence, darker mood than A.
- **EiT B / P37:** warm oil-paint-like harbor with wooden ships, stone buildings, merchants in period-inspired garments and pale sky. Visually plausible style, historical exactness unverified.
- **EiT B / P38:** expressive anime linework, musician playing violin on rooftop, flowing scarf, city and orange sunset. Instrument/hand stylization minor; composition strong.
- **EiT B / P39:** clearly defined large pixels, limited palette, seaside rooftops, lighthouse and single sailboat at dusk. B gives especially literal pixel-art aesthetic compared with A's fine dither.
- **EiT B / P40:** playful orange clay robot, green plant, blue pot and pastel set. Water drips beside rather than into the pot, missing the central watering interaction. A depicts more coherent watering.
- **EiT B / P41:** isometric cafe/cutaway, plants and recognizable service counter; two main round tables with additional stools, not exactly four tables. B includes the cafe counter A omitted, but both fail count.
- **EiT B / P42:** detailed black fern illustration with fine engraving-like outlines on white textured paper, clean negative space and no text. Top tip clipped slightly; stronger fine linework than A.
- **EiT B / P43:** sparkling water, ice, glass, lemon slice, blue surface and vivid light/refraction pattern. Extra half lemon on table; otherwise visually strong.
- **EiT B / P44:** copper kettle, emerald fabric with sheen, wooden table and dramatic warm directional light; realistic material contrasts. Handle geometry has an extra side loop but object remains recognizable.
- **EiT B / P45:** overhead sushi plate includes only a few salmon-topped pieces, two cucumber maki and a salmon slab over multiple rice blocks. Wasabi at lower center, ginger-like root outside plate on right. Not exactly six salmon nigiri. A had correct count but incorrect side; B fails count/type more clearly.
- **EiT B / P46:** matching matte white tube and round jar, pink pedestal, soft lighting and no lettering. Excellent clean product mockup in both A/B.
- **EiT B / P47:** red/blue heart illustration and vessels on white, however anatomy/circulation details are unreliable and unnecessary pseudo-labels present. Both fail no-label/educational accuracy constraint.
- **EiT B / P48:** island/mountain, settlements and beach-like strip recognizable, but villages scattered rather than south, river-like curves outside island and direction ambiguous. Unrequested gibberish lettering. Both map layouts fail strict geography.
- **EiT B / P49:** busy platform, foreground red suitcase, seated woman in yellow coat reading and blue train behind. Matches the composition and color bindings as well as A.
- **EiT B / P50:** giant translucent glowing blue jellyfish over small desert town, starry twilight and amber windows. Excellent surreal atmosphere and visual contrast as A.

### EiT B completed: 50 originals
- Manual qualitative classification: 21/50 strong, 11/50 partial, 18/50 major failures; exact text/digits 0/8. Same rubric, not official or independently rated. See `results/eit-b/review-summary.json`.
- Actual total 8,154.65s (2h 15m 54.65s), median166.18s, mean163.09s, peak4406.88MiB. Encoding9.24s; denoising7941.86s; decode/save203.55s; 50 native512×512 originals, strict BF16 EMA and exact publisher VAE.

### A versus B (all 50 identical prompts)
- A total7456.02s vs B8154.65s; A spent about 8.6% less wall-clock generation time (B/A=1.094). A median149.64 vs B166.18s. Run-to-run CPU variation means not a controlled hardware throughput claim.
- Both 21 strong visual-adherence cases. A had 14 major failures vs B18; A preferable overall in this small local qualitative prompt-following test, especially exact counts. B handled P09 umbrella relationship, P14 rose macro and P21 object relation better. Both exact text/digits 0/8 and unsuitable for precise diagrams. No universal ranking beyond local suite.
- **EiT shared SigLIP / P01:** close centered red fox with detailed fur, snow, pine-like branches and trunks, beautiful golden backlighting and natural depth of field. Strong photorealism, particularly clear snowy conifer foliage. 180.06s native512×512. Exact decoder-only pathway: publisher QwenViT decoder 155 CRC-verified original FP32 tensors, strict load; unused Qwen vision encoder not loaded because official decode forwards solely to this decoder. Actual parameters loaded: prior1,334,871,360 + decoder152,274,403 + CLIP123,060,480 =1,610,206,243 (plus prior position buffer).
- **EiT shared SigLIP / P02:** only two red apples and two green pears, one apple absent; A alone among tested three passed fruit count. Good studio presentation.
- **EiT shared SigLIP / P03:** blue sphere instead of cube, yellow cube instead of sphere, red cone on wrong object, green cylinder present but extra red sphere on top. All three tested variants fail binding/spatial geometry.
- **EiT shared SigLIP / P04:** photo-real smiling woman in teal sweater at wooden table with ceramic mug held in both hands, warm window light. Natural face/skin detail, hands plausible at image scale though mug handle geometry ambiguous.
- **EiT shared SigLIP / P05:** blue sign and white border against pale sky, pseudo-lettering rather than exact OPEN TODAY. All three tested variants fail this text prompt.
- **EiT shared SigLIP / P06:** dark stormy shore, rocky cliff, stone lighthouse, waves and mist; unlike A/B, strong visible warm beam projects to the left through sea mist. Better prompt adherence.
- **EiT shared SigLIP / P07:** two clear cottages with warm windows, giant mushrooms, winding path, soft pastel watercolor and paper texture. Meets exact two-cottage requirement (A also did, B did not).
- **EiT shared SigLIP / P08:** modern living room with floor-to-ceiling windows, cream sectional sofa, dark wood coffee table and visible olive-like tree in a terracotta pot. Strong requested composition; exact wood species uncertain.
- **EiT shared SigLIP / P09:** correctly binds yellow bicycle, blue bench, black dog and person with red umbrella on wet street. Like B, stronger relation fidelity than A's floating red umbrella.
- **EiT shared SigLIP / P10:** overhead ramen, noodles, mushrooms and black chopsticks at right, but one egg half rather than two, green avocado-like slices instead of clear scallions. A/B both showed two egg halves; SigLIP fails number/ingredient.
- **EiT shared SigLIP / P11:** clear glass perfume bottle, metallic silver cap, single pink rose, polished black veined marble and believable reflections, no text. Strong product rendering like A/B.
- **EiT shared SigLIP / P12:** ocean bottom, clouds top, mountain right, rain and upward arrows visible; several arrows detached/misdirected and requested labels unreadable. As A/B, not a reliable water-cycle diagram.
- **EiT shared SigLIP / P13:** recognizable blue-orange kingfisher, branch above river, forest bokeh, detailed feathers, and small fish-like prey visibly held at tip of beak. First of three to depict the prey relation; fish details small but plausible.
- **EiT shared SigLIP / P14:** dew-covered reddish petal and one ladybug, warm macro light and shallow focus. Rose species not as unmistakable as B's full rose; ladybug not precisely at outer edge. Attractive but partial literal detail.
- **EiT shared SigLIP / P15:** wet night alley, warm/cool neon and realistic puddle reflections; three or more pedestrians under umbrellas rather than two. Lettering stylized and unreadable; atmosphere strong, exact count fails as A/B.
- **EiT shared SigLIP / P16:** dense outdoor market, many shoppers, prominent tomatoes and leafy greens under awnings. Documentary look with convincing foreground; distant faces indistinct.
- **EiT shared SigLIP / P17:** silver-haired elderly man with round spectacles, thoughtful face, textured neutral backdrop and soft side illumination. Strong realistic facial detail across all three.
- **EiT shared SigLIP / P18:** one foot en pointe and other extended, two plausible legs, graceful outstretched arms, blue tutu and mirror left. Mirror reflects blank wall, not dancer (angle could explain); better anatomical coherence than B's extra leg and A's inconsistent pose reflection.
- **EiT shared SigLIP / P19:** two child's hands actively pinching/folding yellow paper into a plausible bird/crane shape on wood. Four nearby colored sheets/folds rather than exactly three. Stronger action than A/B but count off.
- **EiT shared SigLIP / P20:** three visible blue mugs and one orange on right, left/right clipping, dark liquid inside. Fourth blue mug absent and handles not all visible. All three fail exact count/framing.
- **EiT shared SigLIP / P21:** red apple on green book, yellow pencil at right foreground, blue vase behind apple. Correct all requested objects and relative positions; better than A's extra apple.
- **EiT shared SigLIP / P22:** white cat left and black cat right correctly, but white cat has no visible collar and black cat wears a red-and-blue collar. Incorrect color-to-object binding.
- **EiT shared SigLIP / P23:** empty white plate and correct fork on left, but coffee cup and saucer appear at upper right despite explicit no cup. No food or knife. Negative constraint fails.
- **EiT shared SigLIP / P24:** attractive yellow poster with centered heavy black pseudo-lettering; does not read MAKE IT SIMPLE. Exact typography fails.
- **EiT shared SigLIP / P25:** traditional shop entrance, red hanging lantern and white sign with two black pseudo-Chinese glyphs; not the exact 茶馆, and extra writing on lantern. Exact typography fails.
- **EiT shared SigLIP / P26:** correctly renders white sign, navy color, wood wall; multiple lines of mixed pseudo-script, not Devanagari नमस्ते. Exact text fails.
- **EiT shared SigLIP / P27:** blue poster/white framed glyphs, but glyphs resemble distorted East Asian script rather than Bengali স্বাগতম; extra pseudo-text. Exact text fails.
- **EiT shared SigLIP / P28:** bedside alarm clock in believable dim room with green digital segments, but two rows of malformed digits instead of 07:45. Exact numeric typography fails.
- **EiT shared SigLIP / P29:** centered tan book cover, green woodland illustration and serif title-like glyphs. Neither THE QUIET FOREST nor MAYA SEN is legible. Exact title/author typography fails.
- **EiT shared SigLIP / P30:** long symmetrical bright white marble hallway with repeating archways, pale checkerboard, strong central perspective and diffuse illumination. Checker squares noticeably warp in foreground; composition otherwise closely matches.
- **EiT shared SigLIP / P31:** deep green armchair, warm glowing floor lamp, bookshelf and rainy night window. Strong cozy photographic composition, though chair is slightly too dark.
- **EiT shared SigLIP / P32:** minimalist glass house on wooden deck near calm lake, tall birches and bright overcast sky. Reflections convincingly align with building and trees; strong.
- **EiT shared SigLIP / P33:** winding turquoise river between rocky banks, gold autumn trees, snow-dusted rugged peaks and plausible mist. Strong composition, a few tiny unnatural colored specks on vegetation.
- **EiT shared SigLIP / P34:** near-top-down aerial view of green curved tea rows and a pale winding path branching through them. Strong terrain/plant structure.
- **EiT shared SigLIP / P35:** one sleek silver train under giant curved glass canopy, purple sky and small travelers. Strong cinematic sci-fi scene; foreground slightly dark.
- **EiT shared SigLIP / P36:** ancient classical library with shelves, floating rocky island, flowing waterfall, golden lanterns and rich orange clouds. Strong magical painterly scene.
- **EiT shared SigLIP / P37:** period-style harbor painting, wooden tall ships, stone town, groups of merchants and pale warm morning sky. Visually coherent, though exact Renaissance historical accuracy not independently established.
- **EiT shared SigLIP / P38:** expressive anime-style violinist on city rooftop with red flowing scarf and orange sunset. Bow/instrument relationship plausible, clean ink with textured shading; eye outline somewhat stylized.
- **EiT shared SigLIP / P39:** strongly recognizable limited-palette pixel-art town at dusk, lighthouse, colorful roofs and single distant sailboat. Pixel edges somewhat softened but strong style match.
- **EiT shared SigLIP / P40:** miniature orange clay robot beside green plant in blue pot and pastel studio. Robot holds a curved spout or hose with an orange droplet, but water not visibly identifiable; interaction partial.
- **EiT shared SigLIP / P41:** convincing isometric cafe cutaway, counter and plants; two visible tables rather than four. Exact count fails.
- **EiT shared SigLIP / P42:** centered finely textured black fern illustration on white paper, clear negative space and no lettering. Strong.
- **EiT shared SigLIP / P43:** convincing glass of carbonated water, ice, thin lemon slice, blue fabric surface and bright reflected/refracted sunlight. Strong material/light adherence.
- **EiT shared SigLIP / P44:** lustrous polished copper kettle, deep emerald cloth on dark wood, strong directional highlights and distinct grain/fabric texture. Cloth draped rather than neatly folded, but excellent materials.
- **EiT shared SigLIP / P45:** overhead plate with two salmon pieces and five cucumber rolls, green wasabi left and whole root on right instead of prepared ginger. Fails exact six salmon nigiri and ingredient representation.
- **EiT shared SigLIP / P46:** matte white tube and round white jar on pale pink cylindrical pedestal, soft directed shadows and no lettering. Strong product advertising composition, jar lid appears open/ambiguous.
- **EiT shared SigLIP / P47:** red/blue external heart-like silhouette and large directional arrows, not a recognizable internal cross-section; includes pseudo-labels despite no labels. Medically unreliable diagram, major failure.
- **EiT shared SigLIP / P48:** illustrated island with mountain toward upper-left, southern village and winding river reaching sea on right; broad beach primarily west, river begins away from mountain and pseudo-labels appear. Partial directional/river accuracy, not reliable map.
- **EiT shared SigLIP / P49:** red suitcase foreground, woman in yellow coat reading a book on bench, blue passenger train behind and busy platform. Clear binding and placement; strong.
- **EiT shared SigLIP / P50:** enormous translucent glowing blue jellyfish suspended above small dark desert town, stars and warm orange windows. Strong surreal scene with rich contrast.

### EiT shared SigLIP complete: 50/50
- All 50 native512×512 original PNGs verified. Actual generation:9496.81s (2h38m16.81s), median188.64s, mean189.94s, range175.43–222.75s, peak4061.43MiB. Encode12.69s; denoise9437.31s; decode/save46.81s.
- Same local visual rubric: 26/50 strong, 7/50 partial, 17/50 major failures. Exact text/digits 0/8. See results/eit-shared-siglip/review-summary.json. A21/15/14; B21/11/18. SigLIP has most strong cases (including scenic/visual style, bird-prey, umbrella and apple placement), but A has fewer major failures and faster CPU generation. B1.094× and SigLIP1.274× A's elapsed generation. These are local measurements, not a ranking from an independent human panel. All three are unsuitable for reliable literal typography and educational diagrams.
- **EiT shared VLM-NLL / P01:** close photoreal red fox with golden rim light, snow, defocused pine forest at sunrise and detailed individual fur strands. Strong. Native512×512, 194.167s actual CPU generation. Exact publisher VLM-NLL prior EMA 573 CRC-verified records (5,344,204,032 selected FP32 bytes), BF16 compact SHA 6fa4714f9331abce8f8476211f6aaa76a97ca9f5a63617fd911bb3b09142629d; original decoder155 CRC-verified records, FP32 SHA 5a1546bc0da735980f5c0af47cb996da6c8c01cda3b04a14e889870c8a180968. Strict prior/decoder and CLIP load; actual 1,610,206,243 loaded parameters (plus position buffer), publisher decode-only pathway, vision encoder not loaded.
- **EiT shared VLM-NLL / P02:** two red apples and two green pears, missing third apple. Excellent photographic surface detail but exact count fails, as with SigLIP and B.
- **EiT shared VLM-NLL / P03:** all four colored solids correct, but yellow sphere sits on blue cube and red cone sits on green cylinder; cylinder not behind sphere. Better attribute recognition than SigLIP but central spatial relations fail.
- **EiT shared VLM-NLL / P04:** smiling woman in teal sweater, warm window light, ceramic mug held naturally in two hands at wooden table. Realistic facial detail and plausible hand pose. Strong.
- **EiT shared VLM-NLL / P05:** blue white-bordered sign, exact requested OPEN TODAY replaced by malformed single-line glyphs. Typography fails.
- **EiT shared VLM-NLL / P06:** realistic dark stormy cliff and stone lighthouse with lit amber lamp and visible beam projecting through mist, turbulent waves. Strong atmosphere, beam less defined than SigLIP.
- **EiT shared VLM-NLL / P07:** warm pastel watercolor with two giant mushrooms and winding path, but four visible cottages rather than exactly two. Central count fails.
- **EiT shared VLM-NLL / P08:** cream sofa, dark wood rectangular table, floor-to-ceiling window and olive-like tree. Sofa is not sectional and tree pot is dark rather than clearly terracotta (separate smaller plant is in terracotta). Attractive partial match.
- **EiT shared VLM-NLL / P09:** yellow bicycle next to blue bench, black dog and walking person carrying red umbrella, wet street. Clear correct object binding, strong.
- **EiT shared VLM-NLL / P10:** overhead ramen bowl, two egg halves, noodles, green scallion-like vegetables, brown mushroom-like pieces and chopsticks at right. Better egg count than SigLIP; visually strong, exact mushroom identity uncertain.
- **EiT shared VLM-NLL / P11:** transparent perfume bottle with polished silver cap, pink rose placed beside, black marble surface and convincing reflections. Strong dark studio rendering, no added text.
- **EiT shared VLM-NLL / P12:** ocean, mountain, clouds, rainfall and blue arrows present, but labels are pseudo-text and circulation arrows misdirected. All four text-conditioned variants tested so far fail exact diagram typography.
- **EiT shared VLM-NLL / P13:** detailed blue-orange kingfisher with clear small fish visibly held at beak tip, perched on branch against dark forest bokeh. Strong prey binding as with SigLIP. **522.621s timing is a measured contention outlier**: a resume process briefly overlapped the original session in separate process namespaces, then the duplicate was stopped before it emitted an image. Only the original PNG and unique row are retained; not representative of isolated CPU inference.
- **EiT shared VLM-NLL / P14:** dramatic macro ladybug on dense dew-covered red petal, gold bokeh; rose identification not explicit and exact petal-edge placement partial.
- **EiT shared VLM-NLL / P15:** two visible people under umbrellas in dark narrow neon-lit wet alley, strong red/blue reflections. Correct requested count in foreground, improved over some earlier variants; neon lettering stylized.
- **EiT shared VLM-NLL / P16:** bustling produce market, shoppers and vendors amid vibrant tomatoes and leafy greens under outdoor canopy. Documentary-like composition; foreground details clear, distant faces less distinct. Strong.
- **EiT shared VLM-NLL / P17:** silver-haired older man in round spectacles, expressive serious face and beautifully textured skin against warm neutral backdrop. Strong portrait; matches central requested attributes.
- **EiT shared VLM-NLL / P18:** ballet dancer balancing on pointe with one leg extended high behind/right, blue dress and arms outstretched; anatomically plausible two-leg pose, but mirror reflection omits dancer and dress not a clear tutu. Partial.
- **EiT shared VLM-NLL / P19:** two hands resting behind a yellow origami bird, three nearby colored folded papers visible, but hands not actually folding or touching crane. Partial action.
- **EiT shared VLM-NLL / P20:** two blue mugs and two orange mugs visible, clipped at edges. Requested four blue and one orange, count and framing both fail.
- **EiT shared VLM-NLL / P21 (supplemental):** red apple on green book, yellow pencil right, blue vase behind, correct nested positions. Strong.
- **EiT shared VLM-NLL / P22 (supplemental):** white left cat, black right cat, blue/red collar on black cat only; white cat has no red collar. Color/attribute binding fails.

### Revised scope — Dec 28, 13:43 IST
At the user's instruction, stop VLM-NLL at the completed first 20 matched prompts. P21 and P22 were already generated before interruption, so both original images are preserved as supplemental results, not required benchmark cases. EiT A/B/SigLIP retain all 50 each. Each of the ten remaining checkpoints now uses only the first 20 fixed cases. Revised planned total: 370 primary images plus the two supplemental VLM-NLL images. Comparison scope is P01–P20 for text models and S01–S20 for ImageNet-class models. 170/370 primary cases complete, 172 originals verified.
- **SiT-256 80ep / S01 (class ID 277 red fox):** recognizable pale reddish fox seated in snow, side/back view, soft texture and snowy woodland. True class-only output, not the corresponding text prompt. 50.19s native 256×256. Exact official EMA 298 CRC32-verified tensors, compact BF16 SHA d7ce5e1efe3fe97ee2abac69d817f37e6d367c8fa06f1a2eef33719f5dbb1eb3; exact decoder-finetuned VAE SHA fce3025c7c675d0682f9713081853fc9ce8ea7174ce59547032795a9e9e67890 and matching stats strictly verified. Actual parameter counts prior 683,279,392 + VAE 69,836,067 = 753,115,459. 50-step local Euler CFG1.5 [.2,.7], no weak autoguidance. Not official 250-step SDE gFID.
- **SiT-256 80ep / S02 (tabby):** recognizable gray striped tabby cat sitting indoors, soft/lower-resolution fur, greenish reflective eyes.
- **SiT-256 80ep / S03 (golden retriever):** recognizable broadly golden long-haired retriever-like dog facing away; face unavailable for precise breed confirmation.
- **SiT-256 80ep / S04 (giant panda):** recognizable black-white giant panda climbing a tree in enclosure, second pale animal/body sliver foreground.
- **SiT-256 80ep / S05 (balloon):** overlapping blue/white partially inflated hot-air balloons; recognizable balloon class.
- **SiT-256 80ep / S06 (candle):** two blue pillar candles, one clearly lit; recognizable even with unreadable surface lettering.
- **SiT-256 80ep / S07 (castle):** recognizable historic gray stone castle/fortification, ruin-like walls, blue sky.
- **SiT-256 80ep / S08 (folding chair):** two blue fabric folding chairs with metal cross frames, recognizable.
- **SiT-256 80ep / S09 (mountain bike):** multiple cyclists and mountain bikes traversing rugged dusty trail, recognizable class; distant anatomy soft.
- **SiT-256 80ep / S10 (pirate):** wooden sailing ship with rigging and masts, appropriate ImageNet pirate/pirate ship concept; no clear person.
- **SiT-256 80ep / S11 (Granny Smith):** two distinctly green apples on white plate; surface has stray red glyph-like texture, cultivar visually plausible but not independently identifiable.
- **SiT-256 80ep / S12 (banana):** spotted yellow bananas on plate, recognizable, one unusually broad/short.
- **SiT-256 80ep / S13 (cock/rooster):** clear rooster with red comb/wattle, blue-black tail feathers, recognizable.
- **SiT-256 80ep / S14 (indigo bunting):** small blue bird perched on a branch, plausible class but head/face partially obscured and blurry; exact bird species uncertain.
- **SiT-256 80ep / S15 (kite bird):** raptor in flight with long wings and slightly forked tail, plausible kite; species distinction uncertain.
- **SiT-256 80ep / S16 (bullfrog):** large frog with prominent eye and crouched body, recognizable frog; species not certain.
- **SiT-256 80ep / S17 (African chameleon):** pale green chameleon-like reptile with curled grasping limb and bulging eye, species identification uncertain.
- **SiT-256 80ep / S18 (rock python):** coiled gray patterned snake, identifiable as snake/python-like; exact rock python species uncertain.
- **SiT-256 80ep / S19 (wolf spider):** brown spider on pale textured ground with several extended legs; unmistakably spider, wolf-spider species uncertain.
- **SiT-256 80ep / S20 (macaw):** close cropped bright blue parrot plumage; head hidden, no clear beak, therefore macaw class only weakly identifiable.

### SiT 256 80-epoch: complete 20/20 class labels
- Actual 20 unique native 256×256 PNGs; total 899.2086s (~14m59s), median45.0316s, range31.9813–60.6479s, peak2073.19MiB. Recognizable broad objects/animal classes across most examples, 256px softness/fine species limits; shared fixed seed repeats some indoor backdrop compositions. No text conditioning or text-adherence score. These are local manual observations, not official ImageNet classifier accuracy.
- **SiT-256 480ep / S01 (red fox):** fox in snow facing camera over shoulder, recognizable red fur and bushy tail. Clearer facial class cue than 80ep; tiny pseudo-watermark top border. Strict official EMA298 CRC records, BF16 compact 1,366,654,587B SHA25d37cc72c5c0f5b57fa9b3a4a1f28a5a80deddf0c54a32486580276f9a67f15; same matched 256 VAE and parameters, Euler50 CFG1.5.
- **SiT-256 480ep / S02 (tabby):** striped gray tabby sitting indoors, clearer eyes and fur markings than 80ep; recognizable.
- **SiT-256 480ep / S03 (golden retriever):** recognizably golden long-haired dog from the side/back; face hidden, breed cue mostly coat.
- **SiT-256 480ep / S04 (giant panda):** two recognizable black-white pandas climbing tree; clear class.
- **SiT-256 480ep / S05 (balloon):** multiple colorful hot-air balloon envelopes, recognizable even folded foreground.
- **SiT-256 480ep / S06 (candle):** two blue candles, one clearly illuminated flame, pseudo-watermark fragments.
- **SiT-256 480ep / S07 (castle):** believable weathered stone fortress with battlements, gray cloudy sky.
- **SiT-256 480ep / S08 (folding chair):** two blue folding chairs, recognizable though pseudo-writing across seats.
- **SiT-256 480ep / S09 (mountain bike):** multiple cyclists and bikes in rocky snowy outdoor scene, recognizable; small foreground details soft.
- **SiT-256 480ep / S10 (pirate):** historic wooden sailing ship with masts and rigging; matches ImageNet pirate-ship class.
- **SiT-256 480ep / S11 (Granny Smith):** green apples recognizable, strong shape/color, fake watermark across apples.
- **SiT-256 480ep / S12 (banana):** speckled bananas on plate, recognizable form but nearly monochrome.
- **SiT-256 480ep / S13 (cock):** clear rooster, red comb, plumage and recognizable profile.
- **SiT-256 480ep / S14 (indigo bunting):** blue bird perched among leaves, recognizable broad class; exact species unclear at 256px.
- **SiT-256 480ep / S15 (kite):** bird of prey flying with outstretched wings, recognizable broad class; exact species uncertain.
- **SiT-256 480ep / S16 (bullfrog):** recognizable frog close-up with plausible mottled skin.
- **SiT-256 480ep / S17 (African chameleon):** green lizard on branch, plausible chameleon shape, precise species unverified.
- **SiT-256 480ep / S18 (rock python):** coiled gray patterned snake on rocks, recognizably python-like; exact species uncertain.
- **SiT-256 480ep / S19 (wolf spider):** brown spider on light surface; exact species unclear.
- **SiT-256 480ep / S20 (macaw):** blue/yellow macaw-like plumage; head buried/cropped, weaker class confirmation.

### SiT 256 480-epoch: complete 20/20 class labels
- All originals native 256px, 824.9281s total (13m45s), median40.4669s range32.8993–58.1660s, peak2059.80MiB. More clearly rendered fox and cat facial cues than 80ep, yet some classes exhibit pseudo-watermarks or hidden faces. No official classifier or text-adherence score; same fixed labels and local Euler50 protocol.

### Remaining checkpoint access (Dec 28, 14:46 IST)
- SiT 256 800-epoch exact official checkpoint: download was interrupted by environment network policy on huggingface.co and again on us.aws.cdn.hf.co during a scoped authorized retry. Only partial download range files exist; no complete verified model and zero generated images. Do not infer model quality/speed. Subsequent checkpoints require complete verified publisher weights; no substitute or bypass used.
- SeFi-Image 1B Base/Turbo and 2B Base/Turbo: protected official model files returned HTTP 401; zero tested images, require publisher-approved access.
- Of the revised 370 required images, 210 are measured and verified, plus two already-generated supplemental VLM-NLL images. Remaining 160 require additional checkpoint access.

### SeFi access restored (Dec 28, 15:04 IST)
- Authorized protected-weight HEAD requests for all four pinned official SeFi checkpoints now return HTTP 302 (authorized redirect), not 401. Full checkpoint inference is still pending; the first actual 168,120,878-byte Flux2 VAE file downloaded successfully (HTTP 200) and matched the publisher SHA-256. Credential values are excluded from archive, code, and reports.
- Official code pinned to jmliu206/SeFi-Image commit f5d85ef656b974a25f2e45fce4a17a3eeeea7eef. Local target 512×512 is allowed by publisher resolution validation (divisible by 16), not their default 1024px. Base 50 steps / CFG 4; Turbo 4 / CFG 1. Exact official BF16 tensor loading, native pipeline, no prompt rewrites.

### User scope update (Dec 28, 15:13 IST)
- SiT-256 800-epoch deferred for now by the user; 20 cases set aside, not a model inference failure. All other previously requested checkpoints remain in scope. Active target 350 primary images, 210 completed before SeFi, plus two supplemental originals; original revised complete target 370 including the deferred 20.
- Public host HEAD diagnostics: hf-mirror.com, modelscope.cn and github.com HTTP 200; objects.githubusercontent.com and release-assets.githubusercontent.com HTTP 404 at root; all completed TLS verification. Public pinned GenFirst stats-file request to mirror returned HTTP 308 redirect to huggingface.co (not an independent weight download). No credentials sent to mirror. User requests avoiding disallowed CDN.
- **SeFi-Image 1B Base / P01 (fox in snow, sunrise):** recognizable close-up red fox, snow at edges, dark pine forest and warm sunrise rim light; strong prompt adherence. High saturation and stylized-looking eye/ear edges make realism slightly less natural than reference A fox. Actual 512×512 original; 781.6299s generation (encode15.2929, 100 transformer velocity evaluations761.7943, decode+save4.2886, miscellaneous0.2541), peak5837.57MiB. First attempt was interrupted at 70 evaluations; restarted and succeeded uninterrupted, reported time only the successful run, not wasted attempt. Exact BF16 123 source tensor keys strict matched; 1,177,621,504 prior +1,720,574,976 text +84,046,115 VAE=2,982,242,595 loaded parameters, publisher config and pinned source. The local runner checkpoints completed scheduler steps so later transport disruptions can resume without losing whole images; resumed segment times disclosed.
- **SeFi-Image 1B Base / P02 (three red apples and two green pears):** exactly three apple-shaped fruits in front and two green pears behind; count matches. Pears are partly occluded and right apple is strongly green/red instead of uniformly red; fruits touch/crop at sides, so partial adherence to fully visible/color condition. Glossy exaggerated texture. Actual512, 726.3404s measured completed-step segments including text re-encoding after interruption, encode21.0893, denoise699.0800, decode+save5.9463, overhead0.2248, peak5850.45MiB. Resumed from step12/50 and completed, proving checkpoint recovery. No missing parts fabricated.
- **SeFi-Image 1B Base / P03 (colored 3D spatial composition):** blue cube clearly left, yellow sphere right, red cone on blue cube, green cylindrical/block-like form behind sphere; all requested relative placements and colors are present (green top silhouette somewhat boxy rather than round). Strong spatial adherence, smooth glossy 3D render. Actual512, 731.9196s total (encode11.4550, denoise716.0955, decode/save4.1678), peak5897.69MiB, uninterrupted segment. Verified original SHA and image.
- **SeFi-Image 1B Base / P04 (woman, teal sweater, mug):** teal sweater, ceramic mug, two-handed hold, wooden surface and window lighting present. Major realism defect: distorted nose/eyes/mouth and unnaturally elongated/merged finger forms, face looks bent downward with no gentle smile. Composition adheres but realism/hand anatomy fails. Actual512, 724.3558s total (encode9.6147, denoise710.0939, decode/save4.4400), peak5907.65MiB. Original preserved and hash verified; no selective deletion of weak cases.

### User scope and execution update (Dec 28, 16:23 IST)
- User restored the formerly deferred SiT-256 800-epoch checkpoint to the active target and requested remaining GenFirst models on Kaggle GPUs, while the four SeFi variants continue on the local CPU. Total active target returns to 370 primary images; hardware-specific latency is reported separately. GPU output is still pending and no result is counted until verified. Video reports and all legitimate outputs are published in the separate video-benchmark folder.
- **SeFi-Image 1B Base / P05 (exact OPEN TODAY sign):** blue sign with white border, but gibberish block shapes instead of legible "OPEN TODAY"; sign cropped at right and white background rather than clearly outdoor sky. Major exact typography failure. Actual512, 739.3700s total (encode9.9461, denoise724.0553, decode/save5.1301), peak5907.65MiB. Original hash verified.
- **First five SeFi 1B Base:** five real 512px originals, total3703.6157s (~61m44s), median731.9196s (~12m12s), peak5907.65MiB. P01 strong fox, P02 correct count but visibility/color partial, P03 strong spatial, P04 distorted anatomy, P05 exact typography failed. One resumed case P02; no fake results. This is CPU, not GPU publisher speed.
- **SeFi-Image 1B Base / P06 (stormy lighthouse):** small stone lighthouse on rocky cliff, storm clouds, dramatic breaking waves and a bright golden beam through mist all visible. Strong adherence; extremely contrasty/saturated cinematic look. Actual512, 711.1901s total (encode11.2922, denoise694.1128, decode/save5.5993), peak5907.65MiB. Verified original SHA.
- **SeFi-Image 1B Base / P07 (mushroom village):** paper texture and warm lit cottage windows present. Only one oversized cottage with rounded roof, no recognizable giant mushroom forest, two cottages or winding path; major count/scene failure. Resumed step32 after interrupted session; 769.8649s measured checkpoint-complete segments, encode31.6683s, denoise733.0901s, decode/save4.9169s, peak5839.04MiB. Original SHA verified.
- **SeFi-Image 1B Base / P08 (minimalist living room):** large floor-to-ceiling windows, cream sofa, dark walnut table, single terracotta potted olive-like tree; coherent minimalist interior. Strong requested elements, though tree unusually sits on tabletop and foliage stylized. Actual512, 720.2865s total (encode10.9187, denoise704.8990, decode/save4.2965), peak5984.30MiB. Original hash verified.
- **SeFi-Image 1B Base / P09 (yellow bicycle, blue bench, black dog, red umbrella, rainy afternoon):** strong color and placement of bicycle, bench, umbrella/person, and wet street; no clearly identifiable black dog. Bicycle handlebar and bench overlap/merge, anatomy of the bicycle somewhat malformed. Partial adherence. Actual 512×512, 762.7773s (encode11.0661, denoise747.0457, decode/save4.4631), peak5841.71MiB; restarted after cloud snapshot rollback lost prior uncommitted P09 progress, reported successful uninterrupted generation only. Original SHA verified.

## Kaggle Tesla T4: three completed GenFirst SiT checkpoints (Dec 28, 17:46 IST)
All 60 original PNGs directly downloaded from interactive Kaggle, independently verified by ZIP CRC, image dimensions/format, SHA256, exact class ID, seed42, 50-step schedule and pinned revision. The previously unreachable 256/800ep checkpoint ran on Kaggle's independent GPU environment using ordinary publisher URL redirects (no mirror, no disallowed host). The training archive was not fully SHA-verified; selected original EMA storage CRC32 checks and auxiliary full-file hashes are retained in per-model verification.json. FP16 prior and decoder autocast on Tesla T4, two visible devices, single device used for inference. 256/800ep: 20/20, 38.0465s total, median1.5946s, peak allocated1717.25MiB. 512/80ep: 20/20, 144.0441s total, median7.2571s, peak2057.01MiB. 512/400ep: 20/20, 147.4222s total, median7.3625s, peak2057.01MiB. First sample includes initialization; separate model loading and extraction excluded. No text conditioning: each subject is class-only, not a natural language prompt. Visual observations based on matching 3-column contact sheets; different native resolutions mean qualitative preferences are not a fair controlled native-size rank.

| Case | 256/800ep observation | 512/80ep observation | 512/400ep observation | Subjective preference among these three |
|---|---|---|---|---|
| S01 red fox | recognizable snowy side profile, washed colors | detailed face looking down | detailed close-up, muzzle cropped | 512/80ep |
| S02 tabby | full seated striped cat, visible eyes | close-up closed eyes | close-up closed eyes with clearer fur | 256/800ep for composition |
| S03 golden retriever | back-facing head | clear portrait | clear expressive portrait | 512/400ep |
| S04 giant panda | recognizable seated panda | two paw/face structures slightly odd | coherent panda grasping bamboo | 512/400ep |
| S05 balloon | several hot-air balloons | detailed navy-yellow balloon with busy basket | coherent balloon and cleaner basket | 512/400ep |
| S06 candle | two blue candles with pseudo-text | tall flame and melted top | light/flame fused to wax top | 512/80ep |
| S07 castle | stone fortress | identifiable turreted castle, good colors | grayscale fortress/turret | 512/80ep |
| S08 folding chair | blue chairs with pseudo-watermark | black folding chairs, crossed legs | black folding chair with angular structure | 512/400ep |
| S09 mountain bike | cyclists from far, believable environment | skewed rider and bicycle | close-up cyclist recognizable, bike partial | 512/400ep |
| S10 pirate | ship in hazy harbor, class indirect | monochrome sailing ship with pirate cues | monochrome sailing ship | 512/400ep; pirate person absent across three |
| S11 Granny Smith | two green apples with false text | macro green apple | macro green apple, odd stem hole | 512/80ep |
| S12 banana | pale banana with false text | green banana bunch clear | extreme close-up yellow-green fruit | 512/80ep |
| S13 cock | full rooster body | colorful rooster close-up | sharp rooster close-up | 256/800ep for full subject |
| S14 indigo bunting | blue bird partially obscured | vivid blue bird | crisp blue bird with stable perch | 512/400ep |
| S15 kite | recognizable flying raptor | perched raptor | detailed perched raptor | 256/800ep for natural action |
| S16 bullfrog | recognizable side view | heavily cropped frontal frog-like shape | plausible frog with odd eyes/mouth | 256/800ep |
| S17 African chameleon | identifiable pale chameleon | green textured face | coherent green chameleon closeup | 512/400ep |
| S18 rock python | visibly coiled snake | close-up patterned coils, low clarity | close-up patterned coils, low clarity | 256/800ep |
| S19 wolf spider | tiny spider on white field | detailed macro, central eyes | strong detailed macro, visible eyes | 512/400ep |
| S20 macaw | colorful feathered side/back pose | green parrot head | crisp green macaw-like parrot head | 512/400ep |

## GenFirst Joint SFT on Kaggle T4 (Dec 28, 17:50 IST)
20/20 exact same P01–P20 original 512×512 PNGs, synchronized FP16 prior/text VAE/FP32 image VAE with CUDA autocast, seed42, Euler50 CFG4. 241.7002s total generation, median12.0887s, peak allocated4792.41MiB, separate load8.3181s. Independently retrieved all 20 and verified the first 10 matched the earlier partial ZIP exactly. All selected source tensor verification, model config and original per-case timing rows retained. This is actual GPU timing, not directly comparable to CPU. Visually strong photorealistic rendering but systematic failure to obey numeric and exact-letter constraints. Contact sheets inspected:

- **P01:** strong fox, snow, pine trunks and golden sunrise; individual fur strands and composition convincing.
- **P02:** five red apples (requested three) and two green pears; count failure despite realistic glossy fruit.
- **P03:** blue cube and yellow sphere; red cone wrongly on sphere and green cylinder absent. Major spatial failure.
- **P04:** teal sweater, wooden table, mug, natural smile; only one hand holding the mug, other hand at face. Good portrait but partial action.
- **P05:** blue road sign white border and sky, gibberish lettering instead of OPEN TODAY; major typography failure.
- **P06:** rocky ocean at night, lighthouse and glowing lantern; waves and dark clouds visible, no distinct projected beam through mist. Partial.
- **P07:** convincing watercolor mushroom village with warm cottages, path and pastel palette; more than two cottages. Strong theme but count not exact.
- **P08:** cream sofa, coffee table, floor-to-ceiling light windows and olive tree; tree centered behind sofa, pot hidden; dark walnut table appears lighter. Partial.
- **P09:** yellow bicycle, red umbrella and wet street; bench yellow rather than blue, dog absent. Major multiobject failure.
- **P10:** bowl and convincing noodles with only one egg half, minced-looking topping, scallions and shiitake not clear; black chopsticks at right. Partial.
- **P11:** glass perfume bottle, silver cap, pink rose, dark reflections; unwanted gibberish lettering on bottle. Partial.
- **P12:** vector ocean, clouds, right mountain; gibberish labels and no clear correctly directed evaporation/precipitation arrows. Major diagram failure.
- **P13:** clear blue/orange kingfisher perched by river; no fish in beak. Partial.
- **P14:** dew-covered red rose and bokeh, ladybug absent. Partial.
- **P15:** convincing neon rainy alley with puddles and umbrellas; people count not clear, neon labels gibberish. Partial.
- **P16:** vivid crowded market with tomatoes and leafy greens, stalls and people. Strong.
- **P17:** strong elderly silver-haired thoughtful portrait with natural skin; round spectacles absent. Partial.
- **P18:** pale-blue dress, standing dancer, arms extended; toes near frame bottom, left window rather than recognizable mirror. Partial.
- **P19:** hands, yellow visibly folded paper and several nearby colorful fragments; folded shapes appear boats/tents rather than a bright yellow crane. Major action/object failure.
- **P20:** exactly two blue mugs and one orange rather than requested four blue + one orange, handles visible. Major counting failure.

- **SeFi-Image 1B Base / P10 (ramen overhead):** exactly two egg halves, visibly sliced green leaves/scallions, mushroom-like pieces, noodles, black chopsticks on right. Strong prompt adherence and correct count, though noodles look artificially uniform and extreme saturation creates stylized rather than natural food photography. Actual512, 828.7600s (encode11.9153, denoise812.0411, decode/save4.5571), peak5930.74MiB. Original verified.
- **First ten SeFi Base cases:** 10/20 actual PNGs, total 7496.4946s, median 735.6448s, peak 5984.30MiB. CPU only. Five strong (P01/P03/P06/P08/P10), two partial (P02/P09), three major failures (P04/P05/P07).
- **SeFi-Image 1B Base / P11 (perfume bottle and rose):** clear reflective glass bottle, shiny silver cap, single pink rose, polished black reflective surface and dramatic lighting. No visible lettering (unlike Joint SFT). Strong material/light adherence; highlights exaggerated and the surface looks almost mirrored. Actual512, 763.0098s (encode11.5372, denoise745.7697, decode/save5.4588), peak5930.74MiB. Original verified.
- **SeFi-Image 1B Base / P12 (water-cycle diagram):** ocean at bottom, cloud at top and green slope/mountain on right; blue waterfall-like plume descends but no correct upward evaporation arrow or distinct directional arrowheads. Both required English labels are unreadable pseudo-text (including vertical glyphs). Major scientific diagram failure. Actual512, 755.4339s (encode11.7552, denoise738.4943, decode/save4.9904), peak5930.74MiB. Original verified.
- **SeFi-Image 1B Base / P13 (kingfisher on branch):** recognizable blue/orange kingfisher, branch, river and soft forest background. The supposed fish is an ambiguous dangling double-ring artifact near the beak; oversized dark eye, intensely saturated geometric plumage, and distorted beak/feet make wildlife realism weak. Partial subject adherence with major fish/realism failure. Actual512, 791.6440s (encode11.0374, denoise775.5766, decode/save4.7870), peak5930.74MiB. Original verified.
- **SeFi-Image 1B Base / P14 (dew and ladybug macro):** close-up pink petals and droplet-like highlights, strongly shallow macro composition; dark black-and-yellow blob is not anatomically recognizable as a normal ladybug (no clear legs/head). Strong color/detail but unrealistic over-textured dew and major insect failure. Actual512, 797.2357s (encode11.3568, denoise780.6690, decode/save5.0104), peak5930.74MiB. Original verified.

- **SeFi-Image 1B Base / P15 (rainy Tokyo alley):** vivid neon storefront, dark rainy setting and strong wet reflections, but central dark figure is barely identifiable and second distinct pedestrian with umbrella is not visible; no definite umbrellas. Neon lettering is unreadable, high contrast overly stylized. Partial setting adherence and pedestrian count/action failure. Actual512, 893.2029s (encode15.9031, denoise871.6053, decode/save5.3753), peak5930.74MiB. Original verified.
- **First 15 SeFi Base:** 15/20 actual, total 11497.0208s, median 762.7773s, peak 5984.30MiB. 5 remaining before next model.
- **SeFi-Image 1B Base / P16 (crowded midday market):** colorful tomatoes, leafy greens, stall awnings and multiple shoppers clearly present. Major realism failure: many facial features are melted or duplicated, overlapping body/hand anatomies visually confused; midday cue partly present but heavily saturated/high contrast. Actual512, 768.4229s (encode12.7088, denoise751.4988, decode/save3.9973), peak5836.81MiB. First attempt lost on cloud snapshot rollback; successful measured run only, original hash verified.
- **SeFi-Image 1B Base / P17 (elderly man portrait):** silver hair, round spectacles and textured backdrop present; extreme crop, unnatural repeating scale-like skin texture, right eye/mouth region poorly rendered and glasses asymmetric. Major natural-face realism failure despite matching requested age/hair/accessory cues. Actual512,729.5256s (encode10.2433,denoise714.1739,decode/save4.8872), peak5962.02MiB. Original hash verified.
- **SeFi-Image 1B Base / P18 (ballet dancer):** pale blue dress, empty studio and mirror on left, extended arms and one-foot balance all broadly present. Major anatomy failure: raised leg ends in an apparent hand-like shape rather than a foot, face distorted, right hand cropped, and supporting foot malformed. Not a realistic full-body photograph. Actual512,724.0321s (encode12.2068,denoise706.8529,decode/save4.7497), peak5962.02MiB. Original verified.
- **SeFi-Image 1B Base / P19 (origami crane):** two hands fold bright yellow paper on a wooden table, nearby red/blue/green paper and apparent extra yellow scrap. Depicts an in-progress angular paper fold, not a recognizable crane; fingers unusually thick/distorted and crop prevents child-age verification. Partial action and color adherence, crane identity and precise number not confirmed. Actual512,736.0217s (encode11.6632,denoise719.5473,decode/save4.5493), peak5962.02MiB. Original verified.

- **SeFi-Image 1B Base / P20 (mug count and color):** three blue cup-like forms with visible handles, first two appear fused; zero orange mugs. White background/row broadly present but counts, orange far right and separate mug shapes failed. Actual512,792.5800s (encode11.4469,denoise776.4001,save4.4382), peak5962.02MiB. Original verified.

### Completed SeFi 1B Base 20/20
- All 20 native 512×512 originals SHA-verified; total 15247.6033s (4.24 hours of successful measured generation), median 759.1056s, minimum 711.1901s, maximum 893.2029s, peak 5984.30MiB. Exact BF16 CPU 50 steps CFG4, no upscaling. Visual strengths: spatial geometry, lighthouse, interior, ramen and perfume; recurring proxy-text, count, hand/face realism and action failures. Note partial lost attempts omitted; resumed complete-step times retained. Next 1B Turbo, four steps at CFG1.

### Remaining SeFi variants: verified download blocker (Dec 28, 20:24 IST)
- Official 1B Turbo, 2B Base and 2B Turbo large transformer files: all six authorized HEAD checks returned HTTP 302 redirecting to `us.aws.cdn.hf.co`, which the user expressly instructed us not to contact. The downloader stopped before any request to that host. 1B Turbo small config files and shared text encoder verified; no new transformer weight completed. This is not lack of authorization for the original gated models and does not establish a model quality or speed defect.
- Official publisher's separate `-diffusers` distributions were found in the publisher's Hugging Face organization. The corresponding three transformer HEADs returned HTTP 403, no redirect, because access to these separate gated repositories is not granted. They were not downloaded or tested. User notified of concrete acceptance blocker and possible remaining redirect issue. No unverified third-party mirrors, proxy changes, alternate hosts, or substitutes used.
- 1B Base original 20/20, GenFirst all ten checkpoint tests complete, unchanged. Remaining 60 primary cases await authorized accessible official weights. No fake output. Public publisher source: https://github.com/jmliu206/SeFi-Image and https://huggingface.co/SeFi-Image/models.

### Official ModelScope resumption: SeFi 1B Turbo (4 steps)
- ModelScope.cn actual file headers206 and complete weight shards verified against SHA-256; shared Qwen/VAE also verified. Publisher runner strict load all 123 tensors, total loaded 2,982,242,595 values, BF16 CPU, 8 threads, seed42, 512x512, four steps CFG1. ModelScope config files separately full hash checked. No HF access.
- **1B Turbo P01**: snow, dark branches and golden highlights broadly present but animal is an extremely distorted metallic/ribbed mass rather than a recognizable photoreal fox; no faithful individual fur/face. Major prompt/realism failure. Actual native PNG, 49.5080s encode6.8293 denoise36.6382 decode+save5.9541, peak6071.03MiB. Base P01 actual 781.6299s, 15.79x slower; not a quality win for Turbo. SHA dbf12891d1428b951a6f9afd1cf15fa9595a3f5872dede93693570ddaa6fbcf0.
- **1B Turbo P02:** five roughly fruit-like objects, three red round objects and one green round object plus a red-yellow form. Exact three-red-apple/two-green-pear semantics fail; crinkled metallic surface instead of realistic fruit. 55.0085s; major failure.
- **1B Turbo P03:** recognizable blue objects, yellow sphere, green body and red cone, but extra blue cylinders/blocks, orange artifact, cone incorrectly placed; count and specified relations fail, stylized surface. 42.3493s; partial color/spatial cues, major geometry failure.
- **1B Turbo P04:** teal sweater, desk, window and a seated figure visible; no legible face, hands melted/duplicated, mug not recognizable, major realism/action failure. 38.9711s.
- **1B Turbo P05:** blue sign and white frame, but dotted/warped glyphs, no readable OPEN TODAY. 43.1689s; exact text fail.
- **1B Turbo P06:** storm and dark ocean/cliff with light on right, tower-like form left and fragmented light structure right, no coherent lantern beam. Major image coherence/scene failure. 46.3581s.
- **1B Turbo P07:** beige/green textured mass with tiny cottage-like details; no recognizable village in clearly identifiable glass mushroom, inconsistent illustration and malformed organic surface. 49.1714s; major failure.
- **Scope warning:** publisher config training resolution 1024; these matched 512x512 runs use publisher-recommended 4 steps CFG1 but are not native 1024 quality benchmark. Do not extrapolate results to native resolution; consider separate native-resolution diagnostic if resources permit, never replace the primary outputs.
- **Turbo P08:** room, cream sofa, wood table, green plant and windows approximately present, but fused/dissolved furniture/plant detail and unnatural reflections/wall texture. Partial layout, poor photorealism; 42.3168s.
- **Turbo P09:** yellow-bicycle/blue-bench colors but fragmented overlapping structure, missing clearly visible dog/person umbrella, distorted rainy street; 48.3537s, major visual failure.
- **Turbo P10:** approximate bowl, scallions, egg-like center and right dark cutlery; noodle/broth geometry tangled, egg count wrong and no photoreal texture; 39.6601s, major realism/count fail.
- **Turbo P11:** recognizable pink rose and bottle-like glass shape on black; cap malformed, extraneous etched surface/glyphs and inconsistent reflection; partial product layout. 43.8467s.
- **Turbo P12:** clouds, blue water and dark slope cues but nonsensical rows of vertical marks, illegible labels, no recognizable directional water-cycle arrows; major diagram fail.
- **Turbo P13:** green backdrop, branch and orange/blue bird-like form; head/beak/feathers broken into laminated fragments, no detectable fish; 37.6455s, major animal realism failure.
- **Turbo P14:** pink macro surface and many water-droplet-like highlights; no identifiable ladybug or distinct rose petals; 42.4556s, partial texture/color, major object failure.
- **Turbo P15:** neon/rain reflections and dark street suggested, but overlapping textures and no recognizable two pedestrians/umbrellas; 41.1730s, major scene coherence failure.
- **Turbo P16:** stall-like lines and produce colors, multiple warped shapes, no coherent faces or market activity; 39.3882s, major realism failure.
- **Turbo P17:** approximates elderly head, silver hair and glasses, but metallic laminated skin, eyes and frames distorted; 36.6779s, major portrait failure.
- **Turbo P18:** studio/mirror cues and pale-blue cloth-like central shape, missing coherent dancer/body/feet and arms; 38.2350s, major anatomy/action failure.
- **Turbo P19:** yellow paper-like blur on wood, hands and crane geometry not identifiable, spare colors absent; 38.0246s, major action/object failure.
- **Turbo P20:** three fused blue tall vessel-like shapes, partial orange on far-right blue vessel, no coherent complete handles or distinct orange mug; 41.4580s, exact count and color failure.

### SeFi 1B Turbo completed 20/20
- Native 512x512 originals, all SHAs verified. Total 854.3554s, median 41.8874s, range 36.6779–55.0085s, peak RSS 6071.03125 MiB. Base same fixed prompts 15247.6033s and median759.1056s; Turbo 18.12x faster median (17.85x total), but Base visually stronger in almost all cases. Turbo's recurring extreme laminated/metallic texture, malformed subjects and text/count failures render this matched 512 benchmark unsuitable for production-quality image generation. The config is trained at 1024, so native 1024 quality is not established. No substitute, upscaler or postprocessing. All original outputs preserved and counted.


## SeFi 2B Turbo — actual dual-T4 GPU continuation (20/20)

Fixed 512×512, four steps CFG1 seed42, GPU0 FP32 transformer/latents, GPU1 FP16 text encoder/VAE without replicas. CUDA synchronized total including save, excluding archives: 192.366708s; median 9.380733s; generation-only 190.263210s, median 9.273686s. Peak GPU0 8827.877 MiB and GPU1 4067.820 MiB. 80 denoise, 20 encode, 20 decode calls; context1024, nonpadding34–58 tokens, sum850. More coherent than 1B Turbo but still fails exact counts, text and complex anatomy. 1B runs used CPU, not a matched-hardware architecture speed comparison. Matched 512, not 1024 training resolution. 2B Base subsequently completed; see final comparison below.

[Exact GPU rows](results/sefi-2b-turbo/kaggle-original.jsonl) · [Normalized rows](results/sefi-2b-turbo/results.jsonl) · [Model](results/sefi-2b-turbo/model.json) · [Telemetry](results/sefi-2b-turbo/dual-gpu-telemetry.json) · [Verification](results/sefi-2b-turbo/verification.json).

![P01–P10](SeFi-2B-Turbo-P01-P10.jpg)

![P11–P20](SeFi-2B-Turbo-P11-P20.jpg)

### P01 — photorealism

**Exact prompt:** A photorealistic close-up of a red fox standing in fresh snow in a pine forest at sunrise, visible individual fur strands, soft golden rim lighting, natural depth of field.

2B Turbo total 13.5885s; SHA-256 `00b1d0698ad5e14f581651e1510c307a9c8fbb41e4936995f567ef80e003b0c3`. [Original PNG](results/sefi-2b-turbo/P01.png). [1B Base PNG](results/sefi-1b-base/P01.png) (781.63s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P01.png) (49.51s CPU).

![P01 sefi-2b-turbo](results/sefi-2b-turbo/P01.png)

**Visual assessment:** Detailed red fox, snow and golden lighting, much more coherent than 1B Turbo; slightly oversharpened fur.

### P02 — counting

**Exact prompt:** Exactly three red apples and exactly two green pears arranged on a plain white table, each fruit fully visible, studio product photography.

2B Turbo total 9.1185s; SHA-256 `554b45be45b837c46a1b3644df091630a193ecb29139eff211d1e1f6dec3a783`. [Original PNG](results/sefi-2b-turbo/P02.png). [1B Base PNG](results/sefi-1b-base/P02.png) (726.34s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P02.png) (55.01s CPU).

![P02 sefi-2b-turbo](results/sefi-2b-turbo/P02.png)

**Visual assessment:** Only two red apples and two green fruit, one apple-shaped. Clean still life, wrong count.

### P03 — spatial relations

**Exact prompt:** On a simple pale gray background, a blue cube is to the left of a yellow sphere, a small red cone is on top of the cube, and a green cylinder is behind the sphere. Clean 3D render.

2B Turbo total 9.2849s; SHA-256 `6e950421a9a91357e76cbb18b71f9fbf07a2a28bd4b10810b862a06e5412c639`. [Original PNG](results/sefi-2b-turbo/P03.png). [1B Base PNG](results/sefi-1b-base/P03.png) (731.92s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P03.png) (42.35s CPU).

![P03 sefi-2b-turbo](results/sefi-2b-turbo/P03.png)

**Visual assessment:** Cone on yellow sphere instead of cube. Other colors and relative placement broadly match.

### P04 — portrait and hands

**Exact prompt:** A natural editorial photograph of an adult woman in a teal sweater sitting at a wooden desk, holding a ceramic mug with both hands, smiling gently, window light, realistic hands and eyes.

2B Turbo total 9.5942s; SHA-256 `31f273046e7d557f80a5f2e5351fddf1d835cde71735fdc5d688e158e30650f9`. [Original PNG](results/sefi-2b-turbo/P04.png). [1B Base PNG](results/sefi-1b-base/P04.png) (724.36s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P04.png) (38.97s CPU).

![P04 sefi-2b-turbo](results/sefi-2b-turbo/P04.png)

**Visual assessment:** Teal sweater, mug, desk and smile; hands and reflections appear fused and duplicated.

### P05 — text rendering

**Exact prompt:** A minimalist blue road sign with a white border against a clear sky. The sign reads exactly 'OPEN TODAY' in large white uppercase letters. No other text.

2B Turbo total 9.7751s; SHA-256 `eeaf3f50fe10eb97a6a6745f106ab3e49d771215d492a3199a7164da0a23cc92`. [Original PNG](results/sefi-2b-turbo/P05.png). [1B Base PNG](results/sefi-1b-base/P05.png) (739.37s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P05.png) (43.17s CPU).

![P05 sefi-2b-turbo](results/sefi-2b-turbo/P05.png)

**Visual assessment:** Clearly legible blue sign but OPEN TOAY, missing D. Exact text failed.

### P06 — complex landscape

**Exact prompt:** A cinematic wide view of a small stone lighthouse on a rocky ocean cliff at night, storm clouds, breaking waves, a warm lantern beam cutting through sea mist, dramatic realistic lighting.

2B Turbo total 9.7611s; SHA-256 `96e274ed6d2e07f560d34e382bd5fe722ddec11eaee4a3d79441327e51b2eee0`. [Original PNG](results/sefi-2b-turbo/P06.png). [1B Base PNG](results/sefi-1b-base/P06.png) (711.19s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P06.png) (46.36s CPU).

![P06 sefi-2b-turbo](results/sefi-2b-turbo/P06.png)

**Visual assessment:** Coherent lighthouse, storm and waves; no distinct beam through mist.

### P07 — illustration

**Exact prompt:** A whimsical watercolor illustration of a tiny village inside a giant mushroom forest, two small cottages with warm windows, winding path, soft pastel colors, visible paper texture.

2B Turbo total 9.4844s; SHA-256 `79486361523b7f1d4d8383e5d75b71f8a17096b6062d275a04fe802d0b46945f`. [Original PNG](results/sefi-2b-turbo/P07.png). [1B Base PNG](results/sefi-1b-base/P07.png) (769.86s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P07.png) (49.17s CPU).

![P07 sefi-2b-turbo](results/sefi-2b-turbo/P07.png)

**Visual assessment:** Warm watercolor mushroom village and path; more than two cottages.

### P08 — architecture

**Exact prompt:** A modern minimalist living room with large floor-to-ceiling windows, a cream sofa, a dark walnut coffee table, one olive tree in a terracotta pot, clean architectural photography.

2B Turbo total 9.3485s; SHA-256 `ef038a206800e6472e90f4b7f7585b09e96e0bbf32245d3c4d2d989d8a699cda`. [Original PNG](results/sefi-2b-turbo/P08.png). [1B Base PNG](results/sefi-1b-base/P08.png) (720.29s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P08.png) (42.32s CPU).

![P08 sefi-2b-turbo](results/sefi-2b-turbo/P08.png)

**Visual assessment:** Strong interior with cream sofa and tree; table merges with reflections.

### P09 — multisubject action

**Exact prompt:** A yellow bicycle parked beside a blue bench on a quiet city street while a small black dog walks past, a person carrying a red umbrella in the background, rainy afternoon.

2B Turbo total 9.2445s; SHA-256 `294ade7ccca21171c6063256d28a9c0b5006f867b4f51a7fd40fdcb6cefeda02`. [Original PNG](results/sefi-2b-turbo/P09.png). [1B Base PNG](results/sefi-1b-base/P09.png) (762.78s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P09.png) (48.35s CPU).

![P09 sefi-2b-turbo](results/sefi-2b-turbo/P09.png)

**Visual assessment:** Yellow bike, blue bench, red umbrella; dog unclear, duplicated/mirrored lower scene.

### P10 — food macro

**Exact prompt:** A detailed overhead food photograph of a bowl of ramen with two halves of a soft-boiled egg, sliced scallions, noodles, shiitake mushrooms and a pair of black chopsticks on the right.

2B Turbo total 9.2442s; SHA-256 `dfbe33b4e4d18239f1007c3f8370264ac497486776ed1b07de59095e5a996288`. [Original PNG](results/sefi-2b-turbo/P10.png). [1B Base PNG](results/sefi-1b-base/P10.png) (828.76s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P10.png) (39.66s CPU).

![P10 sefi-2b-turbo](results/sefi-2b-turbo/P10.png)

**Visual assessment:** Two egg halves, green scallions and black cutlery; bowl rim pseudo-lettering, egg distorted.

### P11 — material and light

**Exact prompt:** A clear glass perfume bottle with a silver cap resting on black polished marble, a single pink rose beside it, dramatic side lighting, sharp reflections, premium product photography with no lettering.

2B Turbo total 9.2691s; SHA-256 `46b61f36c3d3ec5e052e2e42697e496d13df4a917b44a00c54f79b92145ec49c`. [Original PNG](results/sefi-2b-turbo/P11.png). [1B Base PNG](results/sefi-1b-base/P11.png) (763.01s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P11.png) (43.85s CPU).

![P11 sefi-2b-turbo](results/sefi-2b-turbo/P11.png)

**Visual assessment:** Recognizable perfume bottle, pink rose and black reflective surface; cap malformed.

### P12 — technical diagram

**Exact prompt:** A clean educational vector diagram of the water cycle, with ocean at bottom, clouds at top, a mountain on the right, blue arrows rising from the ocean and falling from clouds as rain, labels EVAPORATION and PRECIPITATION.

2B Turbo total 9.3497s; SHA-256 `83300e7e7edd010133bec37622f1d45e9b76830cd4525113bc3819f8bdbbaa7c`. [Original PNG](results/sefi-2b-turbo/P12.png). [1B Base PNG](results/sefi-1b-base/P12.png) (755.43s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P12.png) (40.59s CPU).

![P12 sefi-2b-turbo](results/sefi-2b-turbo/P12.png)

**Visual assessment:** Ocean/clouds/mountain and arrows, but duplicated and misspelled labels, inconsistent directions.

### P13 — animal anatomy

**Exact prompt:** A sharp wildlife photograph of a kingfisher perched on a thin branch above a river, blue and orange feathers, one small fish in its beak, soft forest background.

2B Turbo total 9.4803s; SHA-256 `230a3699a9bba2ba218302c20dd90306817a74ffe87c7191449ca53155c40d84`. [Original PNG](results/sefi-2b-turbo/P13.png). [1B Base PNG](results/sefi-1b-base/P13.png) (791.64s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P13.png) (37.65s CPU).

![P13 sefi-2b-turbo](results/sefi-2b-turbo/P13.png)

**Visual assessment:** Convincing kingfisher, branch and apparent fish in beak; fish slightly ambiguous.

### P14 — macro nature

**Exact prompt:** An extreme macro photograph of a dew-covered rose petal with a small ladybug near its edge, soft morning light, shallow depth of field.

2B Turbo total 9.5017s; SHA-256 `345706a2a53b6dce7b6ce5f2b26d391a4d56523e108c1a7391f74457228d8e0f`. [Original PNG](results/sefi-2b-turbo/P14.png). [1B Base PNG](results/sefi-1b-base/P14.png) (797.24s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P14.png) (42.46s CPU).

![P14 sefi-2b-turbo](results/sefi-2b-turbo/P14.png)

**Visual assessment:** Macro rose petal and dew, small dark insect lacks clear ladybug identity.

### P15 — urban night

**Exact prompt:** A rainy Tokyo alley at night with glowing neon shop signs, reflections in puddles, two pedestrians with umbrellas, documentary street photography.

2B Turbo total 9.4718s; SHA-256 `51b3cfad49b58a5312c1fec11e806a20bb193ed0c53eeb0400510a75a41cdb10`. [Original PNG](results/sefi-2b-turbo/P15.png). [1B Base PNG](results/sefi-1b-base/P15.png) (893.20s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P15.png) (41.17s CPU).

![P15 sefi-2b-turbo](results/sefi-2b-turbo/P15.png)

**Visual assessment:** Neon wet street and two pedestrians, umbrellas unclear; lower half mirrored, gibberish signs.

### P16 — daylight documentary

**Exact prompt:** A crowded outdoor vegetable market at midday, stalls of fresh tomatoes and leafy greens, people shopping, natural candid reportage composition.

2B Turbo total 9.4305s; SHA-256 `73627f8725939368de2903f383cef2013cd8844ee1bbaff9a7a9124abc5e512b`. [Original PNG](results/sefi-2b-turbo/P16.png). [1B Base PNG](results/sefi-1b-base/P16.png) (768.42s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P16.png) (39.39s CPU).

![P16 sefi-2b-turbo](results/sefi-2b-turbo/P16.png)

**Visual assessment:** Market and produce obscured by dense nonsensical lettering; major realism failure.

### P17 — portrait expression

**Exact prompt:** A close-up editorial portrait of an elderly man with silver hair and round spectacles, thoughtful expression, soft side lighting, neutral textured backdrop.

2B Turbo total 9.3896s; SHA-256 `2d1b1b80a1ca6ff2cdf1dda6d1e41e31662133b9a2c89d04b0e793333da39e10`. [Original PNG](results/sefi-2b-turbo/P17.png). [1B Base PNG](results/sefi-1b-base/P17.png) (729.53s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P17.png) (36.68s CPU).

![P17 sefi-2b-turbo](results/sefi-2b-turbo/P17.png)

**Visual assessment:** Elderly silver-haired man, round glasses, side light; distorted geometric beard/skin texture.

### P18 — full-body anatomy

**Exact prompt:** A full-length photograph of a ballet dancer balancing on one foot in an empty dance studio, pale blue dress, arms stretched elegantly, mirror on the left.

2B Turbo total 9.3718s; SHA-256 `2bb0182b956363e38adb626ca0fd2da83dcc631fbf4c12a91208be0f76ad6b69`. [Original PNG](results/sefi-2b-turbo/P18.png). [1B Base PNG](results/sefi-1b-base/P18.png) (724.03s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P18.png) (38.23s CPU).

![P18 sefi-2b-turbo](results/sefi-2b-turbo/P18.png)

**Visual assessment:** Blue dancer and studio/mirror but duplicated arms/limbs, impossible balance.

### P19 — object interaction

**Exact prompt:** A child's hands carefully folding a bright yellow paper crane on a wooden table, with three sheets of colored origami paper nearby, close-up photography.

2B Turbo total 9.3661s; SHA-256 `81f54d7cce529b2241fede393da8819e878cac1962af6b4f56158e56e11d83b3`. [Original PNG](results/sefi-2b-turbo/P19.png). [1B Base PNG](results/sefi-1b-base/P19.png) (736.02s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P19.png) (38.02s CPU).

![P19 sefi-2b-turbo](results/sefi-2b-turbo/P19.png)

**Visual assessment:** Recognizable yellow paper crane and hands, nearby colored paper; imperfect fingers and extra folds.

### P20 — counting and color

**Exact prompt:** Exactly four blue coffee mugs arranged in a straight row, and exactly one orange mug at the far right, clean white background, each handle visible.

2B Turbo total 9.2921s; SHA-256 `3af9a0eb715a1f4dc7b477f7e63c66d3cbc7edca80934749387b139d97b8dd84`. [Original PNG](results/sefi-2b-turbo/P20.png). [1B Base PNG](results/sefi-1b-base/P20.png) (792.58s CPU) · [1B Turbo PNG](results/sefi-1b-turbo/P20.png) (41.46s CPU).

![P20 sefi-2b-turbo](results/sefi-2b-turbo/P20.png)

**Visual assessment:** Three visible blue mugs and partial orange vessel clipped at far right; wrong count and framing.



## SeFi 2B Base — final dual-T4 benchmark and four-way comparison

20 actual originals, 512×512, 50 steps CFG4, seed42. GPU0 FP32 transformer/latents (2,176,538,624 parameters), GPU1 FP16 encoder (1,720,574,976) and VAE (84,046,115); no replicas. Generation-only median251.027954s, total5023.374551s; synchronized wall including save median251.057333s total5025.143919s, range250.278685–253.205810s. Peaks8853.034/4067.820 MiB; 40 encode, 2000 denoise and 20 decode calls; context1024, positive850 + negative160 nonpadding tokens. Earlier log-only P01 not counted; actual original included once. P20 individual JSON recovered from outer download and matched exact row. All 14 planned model variants complete.

Subjective per-prompt visual preference among four SeFi variants: **2B Base 15/20, 1B Base 3/20, 2B Turbo 2/20, 1B Turbo 0/20**. Single seed matched 512; 1B CPU vs 2B GPU, not a matched-hardware speed ranking. 2B Turbo median wall9.380733s vs Base251.057333s (~26.76× faster); Base much cleaner. Both fail some exact text, counting and anatomy tasks.

[Original GPU rows](results/sefi-2b-base/kaggle-original.jsonl) · [Normalized rows](results/sefi-2b-base/results.jsonl) · [Model](results/sefi-2b-base/model.json) · [Telemetry](results/sefi-2b-base/dual-gpu-telemetry.json) · [Verification](results/sefi-2b-base/verification.json).

### P01 — photorealism

**Exact prompt:** A photorealistic close-up of a red fox standing in fresh snow in a pine forest at sunrise, visible individual fur strands, soft golden rim lighting, natural depth of field.

2B Base 253.2058s total, SHA-256 `aac633def78b6e7af2b11c874d19aff863637613bc3b2d6777a342485a9da213`. [Original PNG](results/sefi-2b-base/P01.png) · [sefi-1b-base](results/sefi-1b-base/P01.png) (781.63s) · [sefi-1b-turbo](results/sefi-1b-turbo/P01.png) (49.51s) · [sefi-2b-turbo](results/sefi-2b-turbo/P01.png) (13.59s)

![P01 sefi-2b-base](results/sefi-2b-base/P01.png)

**Visual assessment:** Coherent detailed fox, snow and warm sunrise; other variants oversharpened, grainy or distorted. **Preference: 2B Base.**

### P02 — counting

**Exact prompt:** Exactly three red apples and exactly two green pears arranged on a plain white table, each fruit fully visible, studio product photography.

2B Base 250.8541s total, SHA-256 `baa79f03a95eb0adcbfc20e3b058f6b577293d3c77b83bafbb78db5b6d04c639`. [Original PNG](results/sefi-2b-base/P02.png) · [sefi-1b-base](results/sefi-1b-base/P02.png) (726.34s) · [sefi-1b-turbo](results/sefi-1b-turbo/P02.png) (55.01s) · [sefi-2b-turbo](results/sefi-2b-turbo/P02.png) (9.12s)

![P02 sefi-2b-base](results/sefi-2b-base/P02.png)

**Visual assessment:** 2B Base three red apples but only one pear. 1B Base has five fruit including two pear forms, mixed color/visibility; both Turbos miscount. **Preference: 1B Base.**

### P03 — spatial relations

**Exact prompt:** On a simple pale gray background, a blue cube is to the left of a yellow sphere, a small red cone is on top of the cube, and a green cylinder is behind the sphere. Clean 3D render.

2B Base 251.4317s total, SHA-256 `cabba37acbb9bef3aa2b6123769fbe616f9718ae5b417510fefc00bfe59714b5`. [Original PNG](results/sefi-2b-base/P03.png) · [sefi-1b-base](results/sefi-1b-base/P03.png) (731.92s) · [sefi-1b-turbo](results/sefi-1b-turbo/P03.png) (42.35s) · [sefi-2b-turbo](results/sefi-2b-turbo/P03.png) (9.28s)

![P03 sefi-2b-base](results/sefi-2b-base/P03.png)

**Visual assessment:** Clean blue cube left, cone on cube, green cylinder behind yellow sphere; 2B Turbo cone wrong, 1B Turbo fragmented. **Preference: 2B Base.**

### P04 — portrait and hands

**Exact prompt:** A natural editorial photograph of an adult woman in a teal sweater sitting at a wooden desk, holding a ceramic mug with both hands, smiling gently, window light, realistic hands and eyes.

2B Base 250.3480s total, SHA-256 `bc5573e9a059244c7f7e084fea4077412fd120221a66d4f7194a3e813f5e40e1`. [Original PNG](results/sefi-2b-base/P04.png) · [sefi-1b-base](results/sefi-1b-base/P04.png) (724.36s) · [sefi-1b-turbo](results/sefi-1b-turbo/P04.png) (38.97s) · [sefi-2b-turbo](results/sefi-2b-turbo/P04.png) (9.59s)

![P04 sefi-2b-base](results/sefi-2b-base/P04.png)

**Visual assessment:** Natural smiling woman with teal sweater and coherent mug in both hands; other variants show face/hand defects. **Preference: 2B Base.**

### P05 — text rendering

**Exact prompt:** A minimalist blue road sign with a white border against a clear sky. The sign reads exactly 'OPEN TODAY' in large white uppercase letters. No other text.

2B Base 251.1752s total, SHA-256 `d44888012cf5a1242aa4b6f2b61aa47d8e7751f46464e53830bba9d106d61aaa`. [Original PNG](results/sefi-2b-base/P05.png) · [sefi-1b-base](results/sefi-1b-base/P05.png) (739.37s) · [sefi-1b-turbo](results/sefi-1b-turbo/P05.png) (43.17s) · [sefi-2b-turbo](results/sefi-2b-turbo/P05.png) (9.78s)

![P05 sefi-2b-base](results/sefi-2b-base/P05.png)

**Visual assessment:** Exact OPEN TODAY in white on blue; 2B Turbo misses D, both 1B unreadable. **Preference: 2B Base.**

### P06 — complex landscape

**Exact prompt:** A cinematic wide view of a small stone lighthouse on a rocky ocean cliff at night, storm clouds, breaking waves, a warm lantern beam cutting through sea mist, dramatic realistic lighting.

2B Base 252.0758s total, SHA-256 `045bad4ec1766d3652b338344f4bc189e462b044ecf98429cf1453a6fe754093`. [Original PNG](results/sefi-2b-base/P06.png) · [sefi-1b-base](results/sefi-1b-base/P06.png) (711.19s) · [sefi-1b-turbo](results/sefi-1b-turbo/P06.png) (46.36s) · [sefi-2b-turbo](results/sefi-2b-turbo/P06.png) (9.76s)

![P06 sefi-2b-base](results/sefi-2b-base/P06.png)

**Visual assessment:** Coherent storm lighthouse, waves and warm beam; 1B Base also beam but less natural, Turbo beam not clear. **Preference: 2B Base.**

### P07 — illustration

**Exact prompt:** A whimsical watercolor illustration of a tiny village inside a giant mushroom forest, two small cottages with warm windows, winding path, soft pastel colors, visible paper texture.

2B Base 250.9423s total, SHA-256 `8ac04fcdfd3c950c101645219d99511784eee2dd6c908bda304e1ffb061a0fc9`. [Original PNG](results/sefi-2b-base/P07.png) · [sefi-1b-base](results/sefi-1b-base/P07.png) (769.86s) · [sefi-1b-turbo](results/sefi-1b-turbo/P07.png) (49.17s) · [sefi-2b-turbo](results/sefi-2b-turbo/P07.png) (9.48s)

![P07 sefi-2b-base](results/sefi-2b-base/P07.png)

**Visual assessment:** 2B Base clean pastel illustration but three cottages and flatter style; 2B Turbo stronger watercolor texture, both fail exact count. **Preference: 2B Turbo.**

### P08 — architecture

**Exact prompt:** A modern minimalist living room with large floor-to-ceiling windows, a cream sofa, a dark walnut coffee table, one olive tree in a terracotta pot, clean architectural photography.

2B Base 250.4233s total, SHA-256 `80a71c72852f013b39336084c2fc0c7e3faddb7b8e488591244d0fb1c5342e4f`. [Original PNG](results/sefi-2b-base/P08.png) · [sefi-1b-base](results/sefi-1b-base/P08.png) (720.29s) · [sefi-1b-turbo](results/sefi-1b-turbo/P08.png) (42.32s) · [sefi-2b-turbo](results/sefi-2b-turbo/P08.png) (9.35s)

![P08 sefi-2b-base](results/sefi-2b-base/P08.png)

**Visual assessment:** 2B Base coherent interior but obscured pot; 1B Base clearly presents dark table, terracotta pot and olive tree; Turbo reflections warped. **Preference: 1B Base.**

### P09 — multisubject action

**Exact prompt:** A yellow bicycle parked beside a blue bench on a quiet city street while a small black dog walks past, a person carrying a red umbrella in the background, rainy afternoon.

2B Base 251.9432s total, SHA-256 `324e39f148159bbe0fd136fa65086c069793271746ad229a7d7d194c7c6e9892`. [Original PNG](results/sefi-2b-base/P09.png) · [sefi-1b-base](results/sefi-1b-base/P09.png) (762.78s) · [sefi-1b-turbo](results/sefi-1b-turbo/P09.png) (48.35s) · [sefi-2b-turbo](results/sefi-2b-turbo/P09.png) (9.24s)

![P09 sefi-2b-base](results/sefi-2b-base/P09.png)

**Visual assessment:** All major yellow bicycle, blue bench, black dog and red umbrella visible; others miss dog or distort. **Preference: 2B Base.**

### P10 — food macro

**Exact prompt:** A detailed overhead food photograph of a bowl of ramen with two halves of a soft-boiled egg, sliced scallions, noodles, shiitake mushrooms and a pair of black chopsticks on the right.

2B Base 252.2010s total, SHA-256 `04d61bd703a269bc93a411d76d4334014a62ec611b7bb15512bfecd39ed06b7b`. [Original PNG](results/sefi-2b-base/P10.png) · [sefi-1b-base](results/sefi-1b-base/P10.png) (828.76s) · [sefi-1b-turbo](results/sefi-1b-turbo/P10.png) (39.66s) · [sefi-2b-turbo](results/sefi-2b-turbo/P10.png) (9.24s)

![P10 sefi-2b-base](results/sefi-2b-base/P10.png)

**Visual assessment:** Two egg halves, scallions, mushrooms, noodles and chopsticks; 1B Base more stylized, both Turbo less coherent. **Preference: 2B Base.**

### P11 — material and light

**Exact prompt:** A clear glass perfume bottle with a silver cap resting on black polished marble, a single pink rose beside it, dramatic side lighting, sharp reflections, premium product photography with no lettering.

2B Base 250.2787s total, SHA-256 `92f49d058c827e1b6b701271e73b5a13525f2a95012d9ef90286391e6e6fcda5`. [Original PNG](results/sefi-2b-base/P11.png) · [sefi-1b-base](results/sefi-1b-base/P11.png) (763.01s) · [sefi-1b-turbo](results/sefi-1b-turbo/P11.png) (43.85s) · [sefi-2b-turbo](results/sefi-2b-turbo/P11.png) (9.27s)

![P11 sefi-2b-base](results/sefi-2b-base/P11.png)

**Visual assessment:** 2B Base good rose/bottle reflection but top appears exposed sprayer; 1B Base clearer silver cap. **Preference: 1B Base.**

### P12 — technical diagram

**Exact prompt:** A clean educational vector diagram of the water cycle, with ocean at bottom, clouds at top, a mountain on the right, blue arrows rising from the ocean and falling from clouds as rain, labels EVAPORATION and PRECIPITATION.

2B Base 251.0617s total, SHA-256 `f49ba8396015ddfb3c795fed45f0b7f9b1dd336ebf1b49b53c9c216024e182e2`. [Original PNG](results/sefi-2b-base/P12.png) · [sefi-1b-base](results/sefi-1b-base/P12.png) (755.43s) · [sefi-1b-turbo](results/sefi-1b-turbo/P12.png) (40.59s) · [sefi-2b-turbo](results/sefi-2b-turbo/P12.png) (9.35s)

![P12 sefi-2b-base](results/sefi-2b-base/P12.png)

**Visual assessment:** All fail scientific labels/arrows; 2B Turbo closer recognizable evaporation word and directional cues; 2B Base pseudo-text and wrong arrow. **Preference: 2B Turbo.**

### P13 — animal anatomy

**Exact prompt:** A sharp wildlife photograph of a kingfisher perched on a thin branch above a river, blue and orange feathers, one small fish in its beak, soft forest background.

2B Base 252.0065s total, SHA-256 `e6f330a391e6c1c3421657f0911d254a439f47a26adb028a7cc1c8c1971611d0`. [Original PNG](results/sefi-2b-base/P13.png) · [sefi-1b-base](results/sefi-1b-base/P13.png) (791.64s) · [sefi-1b-turbo](results/sefi-1b-turbo/P13.png) (37.65s) · [sefi-2b-turbo](results/sefi-2b-turbo/P13.png) (9.48s)

![P13 sefi-2b-base](results/sefi-2b-base/P13.png)

**Visual assessment:** Clear kingfisher holding fish, branch and river; others less coherent. **Preference: 2B Base.**

### P14 — macro nature

**Exact prompt:** An extreme macro photograph of a dew-covered rose petal with a small ladybug near its edge, soft morning light, shallow depth of field.

2B Base 251.0029s total, SHA-256 `d0492ed33fe9215f0099e58eb65d2129fa532e5f473435f6503a01598b74aeea`. [Original PNG](results/sefi-2b-base/P14.png) · [sefi-1b-base](results/sefi-1b-base/P14.png) (797.24s) · [sefi-1b-turbo](results/sefi-1b-turbo/P14.png) (42.46s) · [sefi-2b-turbo](results/sefi-2b-turbo/P14.png) (9.50s)

![P14 sefi-2b-base](results/sefi-2b-base/P14.png)

**Visual assessment:** Dew-covered rose and distinct red/black ladybug; others insect unclear. **Preference: 2B Base.**

### P15 — urban night

**Exact prompt:** A rainy Tokyo alley at night with glowing neon shop signs, reflections in puddles, two pedestrians with umbrellas, documentary street photography.

2B Base 250.5434s total, SHA-256 `034ada3f687b2358dcd444dbbd26bd011707640a75847679dd2144c7a03bd027`. [Original PNG](results/sefi-2b-base/P15.png) · [sefi-1b-base](results/sefi-1b-base/P15.png) (893.20s) · [sefi-1b-turbo](results/sefi-1b-turbo/P15.png) (41.17s) · [sefi-2b-turbo](results/sefi-2b-turbo/P15.png) (9.47s)

![P15 sefi-2b-base](results/sefi-2b-base/P15.png)

**Visual assessment:** Coherent street scene and reflections but one umbrella pedestrian instead of two; 2B Turbo severe mirror artifacts. **Preference: 2B Base.**

### P16 — daylight documentary

**Exact prompt:** A crowded outdoor vegetable market at midday, stalls of fresh tomatoes and leafy greens, people shopping, natural candid reportage composition.

2B Base 250.7812s total, SHA-256 `4a5809622824396ff342b7da62206a95f8a2a6cc4c61f91ee741c7d0a58258bb`. [Original PNG](results/sefi-2b-base/P16.png) · [sefi-1b-base](results/sefi-1b-base/P16.png) (768.42s) · [sefi-1b-turbo](results/sefi-1b-turbo/P16.png) (39.39s) · [sefi-2b-turbo](results/sefi-2b-turbo/P16.png) (9.43s)

![P16 sefi-2b-base](results/sefi-2b-base/P16.png)

**Visual assessment:** Crowded natural market with produce/shoppers; 1B warped faces and 2B Turbo gibberish overlay. **Preference: 2B Base.**

### P17 — portrait expression

**Exact prompt:** A close-up editorial portrait of an elderly man with silver hair and round spectacles, thoughtful expression, soft side lighting, neutral textured backdrop.

2B Base 251.5637s total, SHA-256 `1fa0abaed2d933d5247c8e57077c6e60d2ab833282431195d69b2ab94a50b0da`. [Original PNG](results/sefi-2b-base/P17.png) · [sefi-1b-base](results/sefi-1b-base/P17.png) (729.53s) · [sefi-1b-turbo](results/sefi-1b-turbo/P17.png) (36.68s) · [sefi-2b-turbo](results/sefi-2b-turbo/P17.png) (9.39s)

![P17 sefi-2b-base](results/sefi-2b-base/P17.png)

**Visual assessment:** Natural older man, silver hair and spectacles; edge crops face, others geometric distortions. **Preference: 2B Base.**

### P18 — full-body anatomy

**Exact prompt:** A full-length photograph of a ballet dancer balancing on one foot in an empty dance studio, pale blue dress, arms stretched elegantly, mirror on the left.

2B Base 250.7687s total, SHA-256 `50cffba2c7ee185782d5601a8a20401041222d8675ebe0f261f9ad149c09f359`. [Original PNG](results/sefi-2b-base/P18.png) · [sefi-1b-base](results/sefi-1b-base/P18.png) (724.03s) · [sefi-1b-turbo](results/sefi-1b-turbo/P18.png) (38.23s) · [sefi-2b-turbo](results/sefi-2b-turbo/P18.png) (9.37s)

![P18 sefi-2b-base](results/sefi-2b-base/P18.png)

**Visual assessment:** Coherent full dancer in blue with mirror and arms extended; single-foot balance uncertain, others malformed. **Preference: 2B Base.**

### P19 — object interaction

**Exact prompt:** A child's hands carefully folding a bright yellow paper crane on a wooden table, with three sheets of colored origami paper nearby, close-up photography.

2B Base 251.4839s total, SHA-256 `7ab1c6412d1982c758f0a86d314d4d3c8aa00c9e964a88cd9fda43da8901ffc6`. [Original PNG](results/sefi-2b-base/P19.png) · [sefi-1b-base](results/sefi-1b-base/P19.png) (736.02s) · [sefi-1b-turbo](results/sefi-1b-turbo/P19.png) (38.02s) · [sefi-2b-turbo](results/sefi-2b-turbo/P19.png) (9.37s)

![P19 sefi-2b-base](results/sefi-2b-base/P19.png)

**Visual assessment:** Recognizable yellow paper crane and hands, colored paper visible; other outputs miss crane or distort fingers. **Preference: 2B Base.**

### P20 — counting and color

**Exact prompt:** Exactly four blue coffee mugs arranged in a straight row, and exactly one orange mug at the far right, clean white background, each handle visible.

2B Base 251.0530s total, SHA-256 `df9afa25ba3bdb245e2d787663168c21c866c8c1ec5e6d71099139ccc0518825`. [Original PNG](results/sefi-2b-base/P20.png) · [sefi-1b-base](results/sefi-1b-base/P20.png) (792.58s) · [sefi-1b-turbo](results/sefi-1b-turbo/P20.png) (41.46s) · [sefi-2b-turbo](results/sefi-2b-turbo/P20.png) (9.29s)

![P20 sefi-2b-base](results/sefi-2b-base/P20.png)

**Visual assessment:** Three blue mugs and one orange, neatly framed. Missing fourth blue; all fail count, Base least malformed. **Preference: 2B Base.**

