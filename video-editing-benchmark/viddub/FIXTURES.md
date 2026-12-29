# VidDub paired source fixtures

Ten original fictional adult portrait clips, 81 frames each at 512×512 and 24 fps; paired original synthetic speech or silence. Inputs have been verified by SHA-256, not all outputs have been generated. D01 has its [actual result](D01/README.md); remaining outputs are pending.

| Case | Scenario | Input video | Target audio | Exact speech |
|---|---|---|---|---|
| D01 | English clear, static | [D01 video](D01/D01-source.mp4) | [D01 audio](D01/D01-target.wav) | Welcome back. This is a speech test. |
| D02 | English fast consonants, zoom | [D02 video](D02/D02-source.mp4) | [D02 audio](D02/D02-target.wav) | Quick bright birds fly over blue fields. |
| D03 | Hindi, natural prior Phonon voice | [D03 video](D03/D03-source.mp4) | [D03 audio](D03/D03-target.wav) | समझाइए कि बारिश कैसे होती है। |
| D04 | Bengali, prior MMS voice | [D04 video](D04/D04-source.mp4) | [D04 audio](D04/D04-target.wav) | আমার নাম আর প্রিয় রং কী ছিল? |
| D05 | Spanish, prior MMS voice, mild occlusion | [D05 video](D05/D05-source.mp4) | [D05 audio](D05/D05-target.wav) | Explícame cómo se forma la lluvia. |
| D06 | French, prior MMS voice, glasses | [D06 video](D06/D06-source.mp4) | [D06 audio](D06/D06-target.wav) | Explique-moi comment se forme la pluie. |
| D07 | English pause and low lighting | [D07 video](D07/D07-source.mp4) | [D07 audio](D07/D07-target.wav) | Stop. Now, please continue. |
| D08 | English additive noise, camera pan | [D08 video](D08/D08-source.mp4) | [D08 audio](D08/D08-target.wav) | The test signal is clear and strong. |
| D09 | English multiple synthetic faces | [D09 video](D09/D09-source.mp4) | [D09 audio](D09/D09-target.wav) | One person should be speaking. |
| D10 | Silence negative control, static | [D10 video](D10/D10-source.mp4) | [D10 audio](D10/D10-target.wav) |  |

[Exact input manifests and original SHA-256 values](cases.json). No real recorded identities or model weights included.
