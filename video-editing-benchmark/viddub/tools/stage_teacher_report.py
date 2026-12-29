#!/usr/bin/env python3
"""Stage one verified VidDub teacher case; no inference or GitHub edits.
Run verifier first, save full actual batch.log in its folder, inspect the
contact sheet, then provide the observed visual assessment on the command line.
"""
import argparse,json,pathlib,re

def stage(d,stamp,visual):
    m=json.loads((d/'metrics.json').read_text());c=m['fixture'];case=m['case'];n=m['completed'];total=40+n;left=90-total;pending=10-n;assert m.get('variant')=='VidDub-SFT 48-step CFG2 BF16' and 1<=n<=10 and case==f'D{n:02d}'
    old=re.search(r'\*\*(\d+)/90 completed\*\*',(d/'prior-0-README.md').read_text());assert old and int(old[1])==total-1,'Previous report is not exactly one case behind; stop rather than overwrite or duplicate.'
    log=(d/'batch.log').read_text();assert f'CASE RESULT {case} 0 ' in log and m['sha256'] in log
    load=re.findall(r'MODEL LOAD DONE ([\d.]+) steps 48 CFG 2\.0',log);t5=re.findall(r'T5 GPU1 DONE \[1, 4096\] ([\d.]+)',log);assert len(load)==len(t5)==1;load,t5=float(load[0]),float(t5[0]);g=m['gpu'];p0,p1=g['0']['peak_mib'],g['1']['peak_mib'];u0,u1=g['0']['max_util'],g['1']['max_util'];a0,a1=g['0']['active'],g['1']['active'];runtime=m['seconds'];corr=m['audio_pearson_zero_lag'];lag=m['audio_peak_lag_ms'];audio='Audio correlation N/A (zero variance or silence).' if corr is None else f'Zero-lag decoded mono 16 kHz Pearson {corr:.8f}; best lag {lag:g} ms. This measures audio alignment, not lip sync.'
    audio+=f" Target/output samples {m['audio_samples'][0]}/{m['audio_samples'][1]}.";speech=c.get('speech_text') or '(silence)'
    (d/'README.md').write_text(f'''# VidDub-SFT teacher — actual {case} dual-T4 inference

**Verified:** {n}/10 teacher cases cumulatively; 10/10 student. Exact 48-step BF16 release, audio CFG 2, seed 0. Scenario: {c['scenario']}; fictional synthetic adult fixture.

| Item | Verified / measured |
|---|---|
| Source | [{case}-source.mp4](../{case}/{case}-source.mp4), 81 frames, 512×512, 24fps, 3.375 s; SHA-256 `{c['video_sha256']}` |
| Target audio | [{case}-target.wav](../{case}/{case}-target.wav), {c['language']}, {c['tts']}: “{speech}”; SHA-256 `{c['audio_sha256']}` |
| Original output | [{case}-teacher.mp4]({case}-teacher.mp4), {m['video']['codec_name']}, 81 frames, 512×512, 24fps, {m['video']['duration']} s; {m['audio']['codec_name']} {m['audio']['sample_rate']} Hz, {m['audio']['duration']} s; {m['bytes']:,} bytes |
| Output SHA-256 | `{m['sha256']}` |
| Case inference/validation | {runtime:.9f} s, excludes model load; separate load {load:.9f} s, T5 GPU1 {t5:.9f} s. |
| Dual T4 | GPU0/GPU1 peak {p0:,}/{p1:,} MiB, max utilization {u0}%/{u1}%, {m['gpu_samples']} samples, active {a0}/{a1}. {m['attention_calls']} bounded exact SDPA calls. |
| Independent decoded differences | RGB MAE {m['pixel_mae']:.8f}/255; {100*m['pixel_changed_gt10_fraction']:.6f}% of pixels any-channel change >10; {m['frames_differed']}/81 frames differ. |
| Audio check | {audio} |
| Evidence | [Receipt](receipt.json), [full run log](batch.log), [case log](case.log), [GPU telemetry](gpu-samples.jsonl), [runner](run_batch.py), [summary](summary.json), [contact sheet](contact.png), [independent measurements](metrics.json). |

## Visual assessment

{visual}

![Matched source, original student and teacher outputs](paired-contact.png)

## Paired measured comparison

| Metric | Student (2 steps, CFG1) | Teacher (48 steps, CFG2) |
|---|---:|---:|
| Case inference seconds | {m['paired_student']['seconds']:.6f} | {runtime:.6f} |
| Source RGB MAE/255 | {m['paired_student']['rgb_mae_to_source']:.6f} | {m['pixel_mae']:.6f} |
| Pixels any-channel change >10 | {100*m['paired_student']['changed_gt10_fraction']:.6f}% | {100*m['pixel_changed_gt10_fraction']:.6f}% |

Teacher/student wall ratio {m['paired_student']['teacher_over_student_wall_ratio']:.4f}×. Student original [here](../{case}/{case}-student.mp4); SHA `{m['paired_student']['sha256']}`. Teacher vs student RGB MAE {m['paired_student']['teacher_student_rgb_mae']:.6f}/255. Lower global pixel change is not necessarily better mouth sync. Measured speed winner: {"student" if m["paired_student"]["seconds"] < runtime else "teacher" if runtime < m["paired_student"]["seconds"] else "tie"}. D01 historical student timing measures inference alone; subsequent cases include validation. Lip-sync quality winner remains unranked without validated phoneme alignment or blind assessment.

## Reproducibility and limits

Kaggle interactive T4×2, 15,360 MiB each; publisher code `175ec80a7b02292c0d374f2c9cdc4374cc1efea8`, [39 verified original weight/resource files](../../viddub-weight-verification.json), Python3.12.3, Torch2.7.1+cu126. T5/VAE GPU1, DiT/VACE/Whisper/adapter GPU0; BF16 emulation, 512-query partitions for large unmasked noncausal SDPA. Original exact settings; earlier verified outputs skipped by hash. No formal SyncNet score or claim of natural-speaker/long-video quality; paired comparison measures timing and decoded frame differences, not lip-sync accuracy. Original checkpoint ZIP {m['checkpoint_bytes']:,} bytes, SHA-256 `{m['checkpoint_sha256']}`, CRC and all success output hashes checked. No weights published.
''')
    for k,path in enumerate(('video-editing-benchmark/README.md','ALL-MODELS-BENCHMARK.md','REMAINING-MODELS.md')):
        f=d/f'prior-{k}-{pathlib.Path(path).name}';s=f.read_text();lines=s.splitlines(keepends=True)
        for i,line in enumerate(lines):
            if k==0 and line.startswith('Ten cases per requested variant;'): lines[i]=f'Ten cases per requested variant; nine variants, 90 target cases. **{total}/90 completed** through actual inference. 40 cases across four models are blocked on permitted exact weights/hardware, and {pending} paired VidDub cases remain, with all 10 student and {n} teacher cases complete on dual T4. Results are not fabricated or equated across unrelated tasks.\n'
            elif k in (0,1) and line.startswith('| VidDub-SFT 48-step |'):lines[i]=f'| VidDub-SFT 48-step | Audio-driven mouth edit | {n}/10 | {"Complete" if n==10 else "In progress"} | {n} exact 48-step BF16 outputs verified; latest {case} {runtime:.2f} s inference. {pending} teacher cases remain. |\n'
            elif k==0 and line.startswith('## Agreed paired VidDub scenarios'):lines[i]=f'## Agreed paired VidDub scenarios (D01–D10 student; D01–{case} teacher verified)\n'
            elif k==0 and 'Current status:' in line and 'model cases completed' in line:lines[i]=re.sub(r'\*\*Current status: \d+/90 model cases completed, \d+ remaining\.\*\*',f'**Current status: {total}/90 model cases completed, {left} remaining.**',line)
            elif k==1 and line.startswith('| Video editing |') and '90 target' in line:lines[i]=f'| Video editing | {total} actual cases, 40 blocked, {pending} pending; 90 target | {total}/90 actual; no claim of inference for blocked/prepared cases | [Editing benchmark](video-editing-benchmark/README.md) |\n'
            elif k==2 and line.startswith('| Video editing | VidDub-SFT 48-step |'):lines[i]=f'| Video editing | VidDub-SFT 48-step | {"Complete" if n==10 else "In progress"} | {n}/10 | {n} exact 48-step BF16 outputs verified; {pending} teacher cases remain. | Audio-driven mouth edit |\n'
            elif k==2 and line.startswith('**Overall image:**'):lines[i]=re.sub(r'\*\*Video editing:\*\* \d+/90 actual; 40 blocked, \d+ pending\.',f'**Video editing:** {total}/90 actual; 40 blocked, {pending} pending.',line)
            elif k==2 and 'Current video-editing queue' in line:lines[i]=re.sub(r'\*\*\d+ remaining \(40 blocked \+ \d+ VidDub\)\*\*',f'**{left} remaining (40 blocked + {pending} VidDub)**',line)
            elif k==0 and 'official weights/resources are downloaded and checksum-verified' in line:lines[i]=re.sub(r'and 10 exact two-step BF16 cases completed(?:; \d+ exact 48-step BF16 teacher cases completed)?\.',f'and 10 exact two-step BF16 cases completed; {n} exact 48-step BF16 teacher cases completed.',line)
        current=''.join(lines);assert current!=s,path;link=('viddub/' if k==0 else 'video-editing-benchmark/viddub/')+case+'-teacher/README.md'
        current+=f'\n\n### VidDub-SFT teacher {case} actual result ({stamp})\n\n[Original {case} source, target audio, output, contact sheet and exact telemetry]({link}). Exact native 48-step BF16 CFG2, seed0, 81 frames at 512×512/24 fps. Verified case inference {runtime:.3f}s, separate model load {load:.3f}s; GPU0/1 peaks {p0:,}/{p1:,} MiB, max utilization {u0}%/{u1}%. Output SHA `{m["sha256"]}`; RGB MAE {m["pixel_mae"]:.4f}/255; no formal lip-sync score. **10/10 student, {n}/10 teacher; {total}/90 actual video editing cases, {left} remaining (40 blocked + {pending} VidDub).** Original verified checkpoint retrieved before next case.\n';(d/f'new-{k}-{pathlib.Path(path).name}').write_text(current)
    f=d/'prior-3-MODEL-SCORECARD.csv';s=f.read_text();new=re.sub(r'^"Video editing","VidDub-SFT 48-step",[^\n]+$',f'"Video editing","VidDub-SFT 48-step","{"Complete" if n==10 else "In progress"}","{n}/10","{n} exact BF16 outputs verified; latest {case} {runtime:.2f} s; {pending} teacher cases pending.","Audio-driven mouth edit","https://github.com/archivv-nptel/menda/blob/main/video-editing-benchmark/README.md"',s,flags=re.M);assert new!=s;(d/'new-3-MODEL-SCORECARD.csv').write_text(new);print('staged',case,'teacher',n,'overall',total,'remaining',left)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('folder',type=pathlib.Path);p.add_argument('stamp');p.add_argument('visual');a=p.parse_args();stage(a.folder,a.stamp,a.visual)
