#!/usr/bin/env python3
"""Prepare the agreed VidDub-SFT 48-step runner from the verified student runner.
No model loading/inference is executed by this utility. The teacher runtime and
VRAM are not verified until an actual successful inference is archived.
"""
import argparse,pathlib,hashlib

def prepare(student,teacher):
    src=student.read_text()
    substitutions={
      'model=runner.load_inference_runtime(w/"VidDub",w,device="cuda:0");assert model["steps"]==2 and model["audio_cfg"]==1.0': 'model=runner.load_inference_runtime(w/"VidDub-SFT",w,device="cuda:0",sft_steps=48,sft_audio_cfg=2.0);assert model["steps"]==48 and model["audio_cfg"]==2.0',
      'viddub-student-results.zip':'viddub-teacher-results.zip',
      'VidDub student 2 steps CFG1 BF16;':'VidDub-SFT teacher 48 steps CFG2 BF16;',
      'STUDENT CASES VERIFIED':'TEACHER CASES VERIFIED',
    }
    for a,b in substitutions.items():
        assert src.count(a)==1,('Unexpected source; do not attempt inference',a)
        src=src.replace(a,b)
    compile(src,str(teacher),'exec')
    assert not teacher.exists(),'Do not overwrite an existing teacher runner; inspect it first.'
    teacher.write_text(src)
    print('PREPARED ONLY: teacher runner',teacher,'sha256',hashlib.sha256(teacher.read_bytes()).hexdigest())
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('student',type=pathlib.Path);p.add_argument('teacher',type=pathlib.Path);a=p.parse_args();prepare(a.student,a.teacher)
