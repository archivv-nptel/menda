# Libra-TTS and Phonon 40M matched multilingual conversations

Actual local CPU test, 18 identical turns per matched language. Libra shared 16-language weights (421,187,521 stored scalars incl codec); Phonon 50,539,363 each EN and HI (including Mimi decoder), separate 74.55MB Q8 models. Bengali Phonon was explicitly rejected, not fabricated. Independent OmniASR automatic readback: errors include ASR, script and number formatting, not a listening MOS. Original native audio retained, separate exact 120s tempo-adjusted listening copies.

| Model | Language/Suite | Turns | Audio seconds | Measured synthesis seconds | Speed × | CER | WER | Native audio | 120s copy |
|---|---|---:|---:|---:|---:|---:|---:|---|---|
| Libra TTS native BF16/FP32 CPU | en/dialogue | 18 | 130.85 | 329.63 | 0.397 | 4.16% | 6.04% | `out/Libra-TTS-en-dialogue-native.wav` | `out/Libra-TTS-en-dialogue-120s.wav` |
| Libra TTS native BF16/FP32 CPU | hi/short | 4 | 23.05 | 62.03 | 0.372 | 15.82% | 26.32% | `out/Libra-TTS-hi-short-native.wav` | — |
| Libra TTS native BF16/FP32 CPU | hi/dialogue | 18 | 136.94 | 358.53 | 0.382 | 9.56% | 18.31% | `out/Libra-TTS-hi-dialogue-native.wav` | `out/Libra-TTS-hi-dialogue-120s.wav` |
| Libra TTS native BF16/FP32 CPU | pa/short | 4 | 23.19 | 61.87 | 0.375 | 18.48% | 35.59% | `out/Libra-TTS-pa-short-native.wav` | — |
| Libra TTS native BF16/FP32 CPU | pa/dialogue | 18 | 138.64 | 360.02 | 0.385 | 9.19% | 25.24% | `out/Libra-TTS-pa-dialogue-native.wav` | `out/Libra-TTS-pa-dialogue-120s.wav` |
| Libra TTS native BF16/FP32 CPU | bn/short | 4 | 24.59 | 64.20 | 0.383 | 16.75% | 38.78% | `out/Libra-TTS-bn-short-native.wav` | — |
| Libra TTS native BF16/FP32 CPU | bn/dialogue | 18 | 131.17 | 350.94 | 0.374 | 9.08% | 25.10% | `out/Libra-TTS-bn-dialogue-native.wav` | `out/Libra-TTS-bn-dialogue-120s.wav` |
| Libra TTS native BF16/FP32 CPU | ur/short | 4 | 28.12 | 72.13 | 0.390 | 23.76% | 38.33% | `out/Libra-TTS-ur-short-native.wav` | — |
| Libra TTS native BF16/FP32 CPU | ur/dialogue | 18 | 139.42 | 367.05 | 0.380 | 47.40% | 57.76% | `out/Libra-TTS-ur-dialogue-native.wav` | `out/Libra-TTS-ur-dialogue-120s.wav` |
| Phonon 40M Q8 CPU | en/dialogue | 18 | 109.45 | 17.06 | 6.415 | 2.31% | 6.04% | `phonon/Phonon40M-en-dialogue-native.wav` | `phonon/Phonon40M-en-dialogue-120s.wav` |
| Phonon 40M Q8 CPU | hi/dialogue | 18 | 107.61 | 15.64 | 6.882 | 15.13% | 24.41% | `phonon/Phonon40M-hi-dialogue-native.wav` | `phonon/Phonon40M-hi-dialogue-120s.wav` |

All exact rows are transcribed below. The original downloadable evidence is `Libra-Phonon-complete-143-tests.zip` (owner-held archive); audio paths below are archive-relative, not GitHub links. The source summary CSV is included in that archive. Binary recordings are not yet mirrored in this repository.

## Matched dialogue reference and readbacks, exact text

### Libra TTS native BF16/FP32 CPU — hi-greeting (nina)
Input: नमस्ते! आज हम एक नई भाषा सीख रहे हैं।
Actual readback: नमस्ते आज हम एक नीं भाषा सीख रहे हैं
CPU: 11.949416701999326 sec, audio: 3.9294583333333333 sec, CER: 7.407407407407407, WER: 11.11111111111111
Audio: `out/hi-greeting.wav`

### Libra TTS native BF16/FP32 CPU — pa-greeting (nina)
Input: ਸਤ ਸ੍ਰੀ ਅਕਾਲ! ਅੱਜ ਅਸੀਂ ਇੱਕ ਨਵੀਂ ਭਾਸ਼ਾ ਸਿੱਖ ਰਹੇ ਹਾਂ।
Actual readback: ਸਤ ਸਰੀਆਕਾਲ ਅੱਜ ਇਸੀਂ एਕ ਨਵੀਂ ਪਾਸ਼ਾ ਸਿਖ ਰਿਆਂ
CPU: 10.838008620000437 sec, audio: 4.1 sec, CER: 28.205128205128204, WER: 72.72727272727273
Audio: `out/pa-greeting.wav`

### Libra TTS native BF16/FP32 CPU — bn-greeting (nina)
Input: নমস্কার! আজ আমরা একটি নতুন ভাষা শিখছি।
Actual readback: নমস্কার আজ আমরা একটি নতুন ভাষাশিকছি
CPU: 10.719669418000194 sec, audio: 4.1 sec, CER: 3.3333333333333335, WER: 28.571428571428573
Audio: `out/bn-greeting.wav`

### Libra TTS native BF16/FP32 CPU — ur-greeting (nina)
Input: السلام علیکم! آج ہم ایک نئی زبان سیکھ رہے ہیں۔
Actual readback: السلام علیکم آج ہم ایک نئی زبان سیکھ رہے ہیں
CPU: 11.32761237900013 sec, audio: 4.5 sec, CER: 0.0, WER: 0.0
Audio: `out/ur-greeting.wav`

### Libra TTS native BF16/FP32 CPU — hi-precision (jon)
Input: सही दूरी 0.003 मिलीमीटर है, 0.03 मिलीमीटर नहीं। बैठक 28 दिसंबर को सुबह 7:15 बजे है।
Actual readback: सही दूरी शूनय पॉइंट शूय शूनय 3 मिलमीर नहीं बैठक 88 दिसंबर को 1सा बजे ै
CPU: 19.929998742999942 sec, audio: 7.46 sec, CER: 43.54838709677419, WER: 63.1578947368421
Audio: `out/hi-precision.wav`

### Libra TTS native BF16/FP32 CPU — pa-precision (jon)
Input: ਸਹੀ ਦੂਰੀ 0.003 ਮਿਲੀਮੀਟਰ ਹੈ, 0.03 ਮਿਲੀਮੀਟਰ ਨਹੀਂ। ਮੀਟਿੰਗ 28 ਦਸੰਬਰ ਨੂੰ ਸਵੇਰੇ 7:15 ਵਜੇ ਹੈ।
Actual readback: ਸਹੀ ਦੂਰੀ ਸਿਫ਼ਰ ਪੋਇਂਟ ਸਿਫ਼ਰ ਸਿਫ਼ਰ 3 ਮਿਲੀਮੀਟਰ ਨਹੀਂ ਮੀਟਿੰਗ 18ਈ ਦਿਸੰਬਰ ਨੂੰ ਸਵੇਰੇ ਸੱਥ ਵਜੇ ਹੈ
CPU: 20.492375543000435 sec, audio: 7.54 sec, CER: 38.46153846153846, WER: 52.63157894736842
Audio: `out/pa-precision.wav`

### Libra TTS native BF16/FP32 CPU — bn-precision (jon)
Input: সঠিক দূরত্ব 0.003 মিলিমিটার, 0.03 মিলিমিটার নয়। সভা 28 ডিসেম্বর সকাল 7:15 টায়।
Actual readback: সঠিক দূরত্ব যদশমিক ননয স মিিমিা নয়সা ৮৮ ডিসেমবর সকাল ৭ বার নেরোটায়
CPU: 22.58925645699992 sec, audio: 8.58 sec, CER: 46.774193548387096, WER: 81.25
Audio: `out/bn-precision.wav`

### Libra TTS native BF16/FP32 CPU — ur-precision (jon)
Input: درست فاصلہ 0.003 ملی میٹر ہے، 0.03 ملی میٹر نہیں۔ اجلاس 28 دسمبر کو صبح 7:15 بجے ہے۔
Actual readback: درست فاصلہ سفر آشاریہ سفر سفر 3 میمیٹر نہیں سفر آشاریہ سفر3 میمیٹر نہیں الاس 88 دسمبر کو ص7 بجے ہے
CPU: 29.353111175000322 sec, audio: 11.105708333333334 sec, CER: 62.295081967213115, WER: 76.19047619047619
Audio: `out/ur-precision.wav`

### Libra TTS native BF16/FP32 CPU — hi-explanation (nina)
Input: क्या आप मुझे बता सकते हैं कि बादल कैसे बनते हैं और बारिश क्यों होती है?
Actual readback: क्या आप मुझे बता सकते हैं कि बादल कैसे बनते हैं और बारिश क्यों होती है
CPU: 15.947038199999952 sec, audio: 5.634458333333333 sec, CER: 0.0, WER: 0.0
Audio: `out/hi-explanation.wav`

### Libra TTS native BF16/FP32 CPU — pa-explanation (nina)
Input: ਕੀ ਤੁਸੀਂ ਮੈਨੂੰ ਦੱਸ ਸਕਦੇ ਹੋ ਕਿ ਬੱਦਲ ਕਿਵੇਂ ਬਣਦੇ ਹਨ ਅਤੇ ਮੀਂਹ ਕਿਉਂ ਪੈਂਦਾ ਹੈ?
Actual readback: ਕੀ ਤੁਸੀਂ ਮੈਨੂੰ ਦੱਸ ਸਕਦੇ ਹੋ ਕਿ ਬੱਦਲ ਕਿਵੇਂ ਬਣਦੇ ਹਨ ਅਤੇ ਮੀਹ ਕਿਉਂ ਪੈਂਦਾ ਹੈ
CPU: 15.085920481999892 sec, audio: 5.36 sec, CER: 1.7857142857142858, WER: 6.25
Audio: `out/pa-explanation.wav`

### Libra TTS native BF16/FP32 CPU — bn-explanation (nina)
Input: আপনি কি আমাকে বলতে পারেন, মেঘ কীভাবে তৈরি হয় এবং বৃষ্টি কেন হয়?
Actual readback: আপনি কী আমাকে বলতে পারেন মেগ কীভাবে তৈরি হয় এবং বৃষ্টি কেন হয়
CPU: 14.518667200999971 sec, audio: 5.36 sec, CER: 3.9215686274509802, WER: 15.384615384615385
Audio: `out/bn-explanation.wav`

### Libra TTS native BF16/FP32 CPU — ur-explanation (nina)
Input: کیا آپ مجھے بتا سکتے ہیں کہ بادل کیسے بنتے ہیں اور بارش کیوں ہوتی ہے؟
Actual readback: ک्यا आپ مझھے बتा سکتے ہیں کہ बाدل کیسے बنتے ہیں اور بाرش کیوں ہوتی ہے
CPU: 15.605008859999998 sec, audio: 5.92 sec, CER: 18.867924528301888, WER: 43.75
Audio: `out/ur-explanation.wav`

### Libra TTS native BF16/FP32 CPU — hi-horror (jon)
Input: सुनसान स्टेशन पर अचानक एक घंटी बजी, लेकिन वहाँ कोई यात्री नहीं था।
Actual readback: सुंसान स्टेशन पर अचानक एक घंटी बची लेकिन वहाँ कोई यात्री नहीं था
CPU: 14.206535086999793 sec, audio: 5.28 sec, CER: 3.8461538461538463, WER: 15.384615384615385
Audio: `out/hi-horror.wav`

### Libra TTS native BF16/FP32 CPU — pa-horror (jon)
Input: ਸੁੰਨੇ ਸਟੇਸ਼ਨ ਉੱਤੇ ਅਚਾਨਕ ਇੱਕ ਘੰਟੀ ਵੱਜੀ, ਪਰ ਉੱਥੇ ਕੋਈ ਯਾਤਰੀ ਨਹੀਂ ਸੀ।
Actual readback: ਸੁੰਨੇ ਸਟੇਸ਼ਨ ਉੱਤੇ ਅਚਾਨਕ ਇਕ ਘੰਟੀ ਵਜੀ ਪਰ ਉੱਥੇ ਕੋਈ ਯਾਤਰੀ ਨਹੀਂ ਸੀ
CPU: 15.457261008999922 sec, audio: 5.44 sec, CER: 3.9215686274509802, WER: 15.384615384615385
Audio: `out/pa-horror.wav`

### Libra TTS native BF16/FP32 CPU — bn-horror (jon)
Input: নির্জন স্টেশনে হঠাৎ একটি ঘণ্টা বেজে উঠল, কিন্তু সেখানে কোনো যাত্রী ছিল না।
Actual readback: নির্জন স্টেশনে হঠাত একটি ঘণ্টা বেজে উঠল কিন্তু সেখানে কোনো যাত্রি ছিল না
CPU: 16.37328638200006 sec, audio: 5.800833333333333 sec, CER: 3.3333333333333335, WER: 15.384615384615385
Audio: `out/bn-horror.wav`

### Libra TTS native BF16/FP32 CPU — ur-horror (jon)
Input: سنسان اسٹیشن پر اچانک ایک گھنٹی بجی، لیکن وہاں کوئی مسافر نہیں تھا۔
Actual readback: سنسان اسٹیشن پر اچانک ایک گھنٹی بجی لیکن وہاں کوئی مسافر نہیں تھا
CPU: 15.841175895000106 sec, audio: 5.84 sec, CER: 0.0, WER: 0.0
Audio: `out/ur-horror.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-01 (nina)
Input: सुप्रभात, आरव। आज हम विज्ञान, गणित, इतिहास और रोज़मर्रा की अंग्रेज़ी के बारे में बात करेंगे। तैयार हो?
Actual readback: सप्रभा आज हम विज्ञान गणित इतिहास और रोज़मर्राकी अंग्रेज़ी के बारे में बात करेंगे तैयार हो
CPU: 29.12940773299988 sec, audio: 10.2 sec, CER: 6.329113924050633, WER: 22.22222222222222
Audio: `out/hi-dialogue-01.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-02 (jon)
Input: जी मैडम, मैं तैयार हूँ। अगर मेरा जवाब गलत हो, तो कृपया मुझे समझाकर ठीक कर दीजिए।
Actual readback: जी मैڈम मैं तैयार हूँ अگर मेरा जवाब غलत हो तो करपیयाँ मुझھे समझा का ठीक कर दीजिए
CPU: 18.940096763999918 sec, audio: 6.98 sec, CER: 13.333333333333334, WER: 41.1764705882353
Audio: `out/hi-dialogue-02.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-03 (nina)
Input: पहले बताओ, समुद्र का पानी गर्म होने पर बादल बनने की प्रक्रिया कैसे शुरू होती है?
Actual readback: पहले बताओ समुद्र का पानी गर्म होने पर बादल बनने की प्रक्रिया कैसे शुरू होती है
CPU: 18.697270201000265 sec, audio: 6.64 sec, CER: 0.0, WER: 0.0
Audio: `out/hi-dialogue-03.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-04 (jon)
Input: सूरज पानी को गर्म करता है। पानी भाप बनकर ऊपर उठता है और हवा में फैल जाता है।
Actual readback: सूरज पानी को गर्म करता है पानी भाप बनकर ऊपर उठता है और हवा में फैल जाता है
CPU: 17.478290326000206 sec, audio: 6.5 sec, CER: 0.0, WER: 0.0
Audio: `out/hi-dialogue-04.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-05 (nina)
Input: बिल्कुल। ऊँचाई पर भाप ठंडी होकर छोटी बूंदों में बदलती है। इन्हीं बूंदों से बादल बनते हैं।
Actual readback: बिल्कुल उंचाी पर भाप ठंडी होकर छोठी बूंदों में बदलती है इनही बूंदों से बादल बनते हैं
CPU: 20.367923408000024 sec, audio: 7.64 sec, CER: 8.571428571428571, WER: 17.647058823529413
Audio: `out/hi-dialogue-05.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-06 (jon)
Input: अब गणित पूछिए। मुझे दशमलव संख्याओं में कभी कभी गलती हो जाती है।
Actual readback: अब गणित पूछि मुझे 1श मलव संख्याओं में कभी-कभी ग़लती हो जाती है
CPU: 15.815275629000098 sec, audio: 5.86 sec, CER: 6.122448979591836, WER: 30.76923076923077
Audio: `out/hi-dialogue-06.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-07 (nina)
Input: एक मशीन में सहनशीलता 0.003 मिलीमीटर है। क्या यह 0.03 मिलीमीटर के बराबर है?
Actual readback: एक मशीन में सहनशीलता शूनयपॉंट शन न 3 ममीर है क्या यह शनयपॉइंट शय 3 मिमीर के बराबर है
CPU: 22.971082370000204 sec, audio: 8.74 sec, CER: 47.36842105263158, WER: 56.25
Audio: `out/hi-dialogue-07.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-08 (jon)
Input: मुझे लगता है कि दोनों बराबर हैं, क्योंकि दोनों में तीन का अंक है।
Actual readback: मुझे लगता है कि दोनों बराबर है क्योंकि दोनों में तीन काँक है
CPU: 13.674268608000148 sec, audio: 4.8 sec, CER: 6.0, WER: 21.428571428571427
Audio: `out/hi-dialogue-08.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-09 (nina)
Input: नहीं। पहली संख्या तीन हजारवें हिस्से की है। दूसरी तीन सौवें हिस्से की है, यानी दस गुना बड़ी।
Actual readback: नਹीं पਹली संख्या 3:00 ਹਿੱसੇ की है दूसरी 30 ਹਿੱसੇ की है यानी 10 ਗुना बड़ी
CPU: 24.011030235000362 sec, audio: 8.76 sec, CER: 46.478873239436616, WER: 55.55555555555556
Audio: `out/hi-dialogue-09.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-10 (jon)
Input: अब समझ आया। मुझे दशमलव के बाद अंकों की जगह ध्यान से देखनी चाहिए।
Actual readback: अब समझ आया मुझे दशमलव के बाद अंकों की जगह ध्यान से देखनी चाहिए
CPU: 16.48306074300035 sec, audio: 6.1 sec, CER: 0.0, WER: 0.0
Audio: `out/hi-dialogue-10.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-11 (nina)
Input: ठीक है। अब एक कहानी सोचो। आधी रात को एक पुरानी प्रयोगशाला में बिना किसी के छुए घंटी बजने लगी।
Actual readback: ठीक है अब एक कहानी सोचो आधी रात को एक पुरानी प्रयोगशाला में बिना किसी के छुए घंटी बचने लगी
CPU: 23.801095497000006 sec, audio: 8.84 sec, CER: 1.408450704225352, WER: 5.0
Audio: `out/hi-dialogue-11.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-12 (jon)
Input: वैज्ञानिक ने डरने के बजाय दरवाजा खोला और देखा कि तेज हवा एक ढीले तार को हिला रही थी।
Actual readback: वैज्ञानिक ने डरने के बजाय दरवाज़ा खोला और देखा कि तेज़ हवा एक ढीले तार को हिला रही थी
CPU: 18.61217514300006 sec, audio: 6.8 sec, CER: 3.076923076923077, WER: 10.526315789473685
Audio: `out/hi-dialogue-12.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-13 (nina)
Input: बहुत अच्छा। किसी अजीब घटना को देखकर हमें पहले प्रमाण खोजना चाहिए, न कि तुरंत निष्कर्ष निकालना चाहिए।
Actual readback: बहुत अच्छा किसी अजीब घटना को देखकर हमें पहले प्रमाण खोजना चाहिए न कि तुरंत निश्कर्श निकालना चाहिए
CPU: 23.331588785999884 sec, audio: 8.66 sec, CER: 2.5, WER: 5.555555555555555
Audio: `out/hi-dialogue-13.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-14 (jon)
Input: हाँ, और उसी तरह इतिहास पढ़ते समय भी हमें तारीख और स्रोत की जाँच करनी चाहिए।
Actual readback: हाँ और उसी तरह इतिहास पढ़ते समय भी हमें तारीख और श्रोध की जाँच करनी चाहिए
CPU: 17.100404600000275 sec, audio: 6.523541666666667 sec, CER: 3.4482758620689653, WER: 6.25
Audio: `out/hi-dialogue-14.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-15 (nina)
Input: हमारी अगली कक्षा गुरुवार, 28 दिसंबर को सुबह 7:15 बजे है। कृपया समय लिख लो।
Actual readback: हमारी अदली कक्षा गुरुवार 88 दिसंबर को सुभा 7 वची पस़े है क्रिप्यास समय लिखलो
CPU: 19.532262678999814 sec, audio: 7.38 sec, CER: 26.785714285714285, WER: 50.0
Audio: `out/hi-dialogue-15.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-16 (jon)
Input: मैंने लिख लिया। धन्यवाद मैडम, आज मुझे विज्ञान और गणित दोनों ज्यादा स्पष्ट समझ आए।
Actual readback: मैंने लिख लिया धन्यवाद मैडम आज मुझे विज्ञान और गणित दोनों ज़्यादा स्पष्ट समझ आए
CPU: 20.493789040000138 sec, audio: 7.86 sec, CER: 1.5625, WER: 6.666666666666667
Audio: `out/hi-dialogue-16.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-17 (nina)
Input: अच्छा काम। घर जाकर बादल बनने की प्रक्रिया अपने शब्दों में समझाना और एक छोटी कहानी लिखना।
Actual readback: अच्छा काम घर जाकर बादल बनने की प्रक्रिया अपने शब्दों में समझाना और एक छोटी कहानी लिखना
CPU: 20.253558312000223 sec, audio: 7.7 sec, CER: 0.0, WER: 0.0
Audio: `out/hi-dialogue-17.wav`

### Libra TTS native BF16/FP32 CPU — hi-dialogue-18 (jon)
Input: ज़रूर। मैं अभ्यास करूँगा और अगली कक्षा में अपनी कहानी सुनाऊँगा। फिर मिलेंगे।
Actual readback: ज़रूर मैं अभ्यास करूँगा और अगली कक्षा में अपनी कहानी सुनाऊँगा फिर मिलेंगे
CPU: 17.834299740999995 sec, audio: 6.707041666666667 sec, CER: 0.0, WER: 0.0
Audio: `out/hi-dialogue-18.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-01 (nina)
Input: সুপ্রভাত, আরাভ। আজ আমরা বিজ্ঞান, গণিত, ইতিহাস এবং দৈনন্দিন ইংরেজি নিয়ে আলোচনা করব। তুমি প্রস্তুত তো?
Actual readback: প আজ আমরা বিজ্ঞান গণিত ইতিহাস এবং দৈননদিন ইংরেজী নিয়ে আলোচনা করব তুমি প্রস্তুত্ব
CPU: 26.310522259999743 sec, audio: 9.88 sec, CER: 18.75, WER: 37.5
Audio: `out/bn-dialogue-01.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-02 (jon)
Input: জি ম্যাডাম, আমি প্রস্তুত। আমার উত্তর ভুল হলে দয়া করে বুঝিয়ে ঠিক করে দেবেন।
Actual readback: যি মাডাম আমি প্রস্তুত আমার উত্তর ভুল হলে দয়া করে বুঝিয়ে ঠিক করে দেবেন
CPU: 16.504227709999668 sec, audio: 6.18 sec, CER: 5.0, WER: 14.285714285714286
Audio: `out/bn-dialogue-02.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-03 (nina)
Input: প্রথমে বলো, সমুদ্রের পানি গরম হলে মেঘ তৈরির প্রক্রিয়া কীভাবে শুরু হয়?
Actual readback: প্রথমে বল সমুদ্রের পানি গরম হলে মেঘ তৈরির প্রক্রিয়া কীভাবে শুরু হয়
CPU: 16.0518028460001 sec, audio: 5.68 sec, CER: 1.7241379310344827, WER: 8.333333333333334
Audio: `out/bn-dialogue-03.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-04 (jon)
Input: সূর্য পানিকে গরম করে। পানি বাষ্প হয়ে ওপরে ওঠে এবং বাতাসে ছড়িয়ে পড়ে।
Actual readback: সুর্য পানিকে গরম করে পানি বাস্প হয়ে ওপরে ওঠে এবং বাতাসে ছড়িয়ে পড়ে
CPU: 16.8723762970003 sec, audio: 6.060041666666667 sec, CER: 3.508771929824561, WER: 15.384615384615385
Audio: `out/bn-dialogue-04.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-05 (nina)
Input: একদম ঠিক। ওপরে বাষ্প ঠান্ডা হয়ে ছোট ছোট জলকণায় পরিণত হয়। এই কণাগুলো মিলেই মেঘ তৈরি করে।
Actual readback: একদম ঠিক উপরে বাসপঠাণ্ডা হয়ে ছোট ছোট জলকনায় পরিণত হয় এই কনাগুলো মিলেই মেঘ তৈরি করে
CPU: 20.89729745700015 sec, audio: 8.12 sec, CER: 8.450704225352112, WER: 29.41176470588235
Audio: `out/bn-dialogue-05.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-06 (jon)
Input: এবার গণিতের প্রশ্ন করুন। দশমিক সংখ্যা নিয়ে আমার মাঝে মাঝে ভুল হয়।
Actual readback: এবার গোণিতের প্রশ্ন করুন দশমিক সংখ্যা নিয়ে আমার মাঝে মাঝে ভুল হয়
CPU: 13.96944558200039 sec, audio: 5.51125 sec, CER: 1.8518518518518519, WER: 8.333333333333334
Audio: `out/bn-dialogue-06.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-07 (nina)
Input: একটি যন্ত্রের সহনসীমা 0.003 মিলিমিটার। এটা কি 0.03 মিলিমিটারের সমান?
Actual readback: একটি যন্ত্রের সহনসীমা  ৩ মিিমিা এটা কি ১দশিক  ৩ মিলিমিটারের সমান
CPU: 21.95602257599967 sec, audio: 8.66 sec, CER: 23.636363636363637, WER: 41.666666666666664
Audio: `out/bn-dialogue-07.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-08 (jon)
Input: আমার মনে হয় দুটো সমান, কারণ দুটোতেই তিন সংখ্যাটি আছে।
Actual readback: আমার মনে হয় দুট সমান কারণ দুটতেই তিন সংখ্যাটি আছে
CPU: 12.089044876999651 sec, audio: 4.48 sec, CER: 4.651162790697675, WER: 20.0
Audio: `out/bn-dialogue-08.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-09 (nina)
Input: না। প্রথম সংখ্যাটি তিন হাজার ভাগের একক। দ্বিতীয়টি তিন শত ভাগের একক, অর্থাৎ দশ গুণ বড়।
Actual readback: না প্রথম সংখ্যাটি ৩ন হাজার ভাগের একক দ্বীতী়টি ৩িন সত ভাগের একক অর্থাৎ ১০গুন বড়
CPU: 21.304496462999396 sec, audio: 8.42325 sec, CER: 13.235294117647058, WER: 37.5
Audio: `out/bn-dialogue-09.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-10 (jon)
Input: এবার বুঝতে পেরেছি। দশমিকের পরে অঙ্কের অবস্থান ভালো করে দেখতে হবে।
Actual readback: এবার বুঝতে পেরেছি দশমিকের পরে অঙ্কের অবস্থান ভালো করে দেখতে হবে
CPU: 15.672388940000019 sec, audio: 5.6435 sec, CER: 0.0, WER: 0.0
Audio: `out/bn-dialogue-10.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-11 (nina)
Input: ঠিক। এবার একটা গল্প ভাবো। মাঝরাতে একটি পুরোনো গবেষণাগারে কেউ স্পর্শ না করেও ঘণ্টা বেজে উঠল।
Actual readback: ঠিএবার একটা গল্পভাব মাঝরাতে একটি পুরণ গবেশনাগারে কেউ স্পর্শ না করেও ঘণ্টা বেজে উঠল
CPU: 24.023287122000056 sec, audio: 8.346958333333333 sec, CER: 9.58904109589041, WER: 37.5
Audio: `out/bn-dialogue-11.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-12 (jon)
Input: বিজ্ঞানী ভয় না পেয়ে দরজা খুললেন এবং দেখলেন প্রবল বাতাসে একটি আলগা তার দুলছিল।
Actual readback: বিজ্ঞানী ভয়না পেয়ে দর্জা খুললেন এবং দেখলেন প্রবল বাতাসে একটি আলগা তার দুলছিল
CPU: 17.38108128399972 sec, audio: 5.92 sec, CER: 1.5384615384615385, WER: 21.428571428571427
Audio: `out/bn-dialogue-12.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-13 (nina)
Input: খুব ভালো। অদ্ভুত কোনো ঘটনা দেখলে আমাদের আগে প্রমাণ খুঁজতে হবে, তাড়াহুড়ো করে সিদ্ধান্ত নেওয়া যাবে না।
Actual readback: খুব ভাল অদ্ভুত কোনো ঘটনা দেখলে আমাদের আগে প্রমাণ খুঁজতে হবে তারা হুড়ো করে সিদ্ধান্ত নেওয়া যাবে না
CPU: 23.425045633999616 sec, audio: 7.9665 sec, CER: 3.5714285714285716, WER: 17.647058823529413
Audio: `out/bn-dialogue-13.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-14 (jon)
Input: হ্যাঁ, ইতিহাস পড়ার সময়ও একইভাবে আমাদের তারিখ এবং তথ্যের উৎস যাচাই করতে হবে।
Actual readback: হ্যা ইতিহাস পড়ার সময়ও একইভাবে আমাদের তারীক এবং তথ্যের উৎস জাচাই করতে হবে
CPU: 19.969658813000024 sec, audio: 6.56 sec, CER: 6.349206349206349, WER: 23.076923076923077
Audio: `out/bn-dialogue-14.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-15 (nina)
Input: আমাদের পরের ক্লাস বৃহস্পতিবার, 28 ডিসেম্বর সকাল 7:15 টায়। সময়টা লিখে রাখো।
Actual readback: আমাদের পরের ক্লাস বৃহোসপ্রতিবার ৮৮ ডেসেম্বার সকাল স বাজগের পোনেডোড়া়টায় সময়টা লিখে রাখ
CPU: 22.31245564300025 sec, audio: 7.818208333333334 sec, CER: 40.98360655737705, WER: 53.84615384615385
Audio: `out/bn-dialogue-15.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-16 (jon)
Input: লিখে রেখেছি। ধন্যবাদ ম্যাডাম, আজ বিজ্ঞান এবং গণিত দুটোই আরও স্পষ্টভাবে বুঝতে পারলাম।
Actual readback: লিখেখ ধর্যবাদ ম্যাডাম আজ বিজ্ঞঞান এবং গণিত দুটই আরও স্পষ্টভাবে বুঝতে পারলাম
CPU: 21.63311917300007 sec, audio: 7.288833333333334 sec, CER: 11.594202898550725, WER: 38.46153846153846
Audio: `out/bn-dialogue-16.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-17 (nina)
Input: ভালো কাজ। বাড়ি গিয়ে মেঘ তৈরির প্রক্রিয়াটি নিজের ভাষায় বোঝাবে এবং একটি ছোট গল্প লিখবে।
Actual readback: ভালকাজ বাড়ি গিয়ে মেঘ তৈরির প্রক্রিয়াটি নিজের ভাষায় বোঝাবে এবং একটি ছোট গলপ লিখতে
CPU: 21.1126928879994 sec, audio: 7.465041666666667 sec, CER: 4.109589041095891, WER: 26.666666666666668
Audio: `out/bn-dialogue-17.wav`

### Libra TTS native BF16/FP32 CPU — bn-dialogue-18 (jon)
Input: অবশ্যই। আমি অনুশীলন করব এবং পরের ক্লাসে নিজের গল্পটি শোনাব। আবার দেখা হবে।
Actual readback: অবশ্যই আমি অনুশীলন করব এবং পরের ক্লাসে নিজের গল্পটি শনাব আবার দেখা হবে
CPU: 19.45481483499998 sec, audio: 6.92 sec, CER: 1.694915254237288, WER: 7.6923076923076925
Audio: `out/bn-dialogue-18.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-01 (nina)
Input: Good morning, Aarav. Today we will talk about science, mathematics, history, and everyday English. Are you ready?
Actual readback: good morning are of today we will talk about science mathematics history and every day english are you ready
CPU: 25.800930443999732 sec, audio: 9.4 sec, CER: 4.444444444444445, WER: 23.529411764705884
Audio: `out/en-dialogue-01.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-02 (jon)
Input: Yes, ma’am, I am ready. If my answer is wrong, please explain it and correct me.
Actual readback: yes ma'am i am ready if my answer is wrong please explain it and correct me
CPU: 18.26192967299994 sec, audio: 6.34 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-02.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-03 (nina)
Input: First tell me: how does the process of forming clouds begin when seawater warms up?
Actual readback: first tell me how does the process of forming clouds begin when sea water warms up
CPU: 17.39781507400039 sec, audio: 5.92 sec, CER: 0.0, WER: 13.333333333333334
Audio: `out/en-dialogue-03.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-04 (jon)
Input: The sun heats the water. Water turns into vapor, rises, and spreads through the air.
Actual readback: the sun heats the water water turns into vapor rises and spreads through the air
CPU: 18.96814545799998 sec, audio: 6.9 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-04.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-05 (nina)
Input: Exactly. Higher up, the vapor cools into tiny droplets. Those droplets come together to form clouds.
Actual readback: exactly higher up the vapor cools into tiny droplets those droplets come together to form clouds
CPU: 19.577380085000186 sec, audio: 7.88 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-05.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-06 (jon)
Input: Now ask me a math question. Sometimes I make mistakes with decimal numbers.
Actual readback: now ask me a math question sometimes i make mistakes with desimal numbers
CPU: 14.649288132000038 sec, audio: 5.731708333333334 sec, CER: 1.639344262295082, WER: 7.6923076923076925
Audio: `out/en-dialogue-06.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-07 (nina)
Input: A machine has a tolerance of 0.003 millimeters. Is that equal to 0.03 millimeters?
Actual readback: a machine has a tolerance of 0.003 mm is that equal to 0.03 mm
CPU: 22.601062103999993 sec, audio: 8.998125 sec, CER: 27.692307692307693, WER: 12.5
Audio: `out/en-dialogue-07.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-08 (jon)
Input: I think they are equal, because both contain the digit three.
Actual readback: i think they are equal because both contain the digit 3hree
CPU: 10.921351928999684 sec, audio: 4.24 sec, CER: 2.0408163265306123, WER: 9.090909090909092
Audio: `out/en-dialogue-08.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-09 (nina)
Input: No. The first number is three thousandths. The second is three hundredths, which is ten times larger.
Actual readback: no the first number is three thousands the second is three hundreds which is ten times larger
CPU: 20.83817804599994 sec, audio: 8.36 sec, CER: 4.938271604938271, WER: 11.764705882352942
Audio: `out/en-dialogue-09.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-10 (jon)
Input: Now I understand. I should pay close attention to the positions of the digits after the decimal point.
Actual readback: now i understand i should pay close attention to the positions of the digits after the decimal point
CPU: 16.74464495500024 sec, audio: 6.42 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-10.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-11 (nina)
Input: Good. Now imagine a story. At midnight, a bell began ringing in an old laboratory without anyone touching it.
Actual readback: good now imagine a story at midnight a bell began ringing in an old laboratory without any one touching it
CPU: 24.27709471299977 sec, audio: 9.469958333333333 sec, CER: 0.0, WER: 10.526315789473685
Audio: `out/en-dialogue-11.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-12 (jon)
Input: Instead of getting scared, the scientist opened the door and saw that a strong wind was moving a loose wire.
Actual readback: instead of getting scared the scientist opened the door and saw that a strong wind was moving a loose wire
CPU: 18.51716769099994 sec, audio: 7.04 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-12.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-13 (nina)
Input: Very good. When we see a strange event, we should look for evidence first, not jump to a conclusion.
Actual readback: very good when we see a strange event we should look for evidence first not jump to a conclusion
CPU: 18.20447471000034 sec, audio: 7.14 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-13.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-14 (jon)
Input: Yes, and in the same way, when studying history, we need to check dates and sources.
Actual readback: yes and in the same way when studying history we need to check dates and sources
CPU: 14.007787519999965 sec, audio: 5.52 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-14.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-15 (nina)
Input: Our next class is on Thursday, December 28, at 7:15 in the morning. Please write down the time.
Actual readback: our next class is on thursday december twenteigth at sevenfifteen in the morning please right down the time
CPU: 18.34816796899986 sec, audio: 7.22 sec, CER: 35.61643835616438, WER: 21.05263157894737
Audio: `out/en-dialogue-15.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-16 (jon)
Input: I wrote it down. Thank you, ma’am. Today I understood both science and mathematics more clearly.
Actual readback: i wrote it down thank you ma'am today i understood both science and mathematics more clearly
CPU: 17.674598994000007 sec, audio: 7.16 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-16.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-17 (nina)
Input: Good work. At home, explain cloud formation in your own words and write a short story.
Actual readback: good work at home explain cloud formation in your own words and write a short story
CPU: 17.722368402999564 sec, audio: 6.82 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-17.wav`

### Libra TTS native BF16/FP32 CPU — en-dialogue-18 (jon)
Input: Of course. I will practice and tell you my story in our next class. See you then.
Actual readback: of course i will practice and tell you my story in our next class see you then
CPU: 15.11314079099975 sec, audio: 6.04 sec, CER: 0.0, WER: 0.0
Audio: `out/en-dialogue-18.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-01 (nina)
Input: ਸਤ ਸ੍ਰੀ ਅਕਾਲ, ਆਰਵ। ਅੱਜ ਅਸੀਂ ਵਿਗਿਆਨ, ਗਣਿਤ, ਇਤਿਹਾਸ ਅਤੇ ਰੋਜ਼ਮਰ੍ਹਾ ਦੀ ਅੰਗਰੇਜ਼ੀ ਬਾਰੇ ਗੱਲ ਕਰਾਂਗੇ। ਤਿਆਰ ਹੋ?
Actual readback: ਸਸੀਆਕਾ ਅੱਜ ਅਸੀਂ ਵਿਕਿਆਨ ਗਣਿਤ ਇਤਿਹਾਸ ਅਤੇ ਰੋਜ਼ਮਰਾ ਦੀ ਅੰਗਰੇਜ਼ੀ ਪਾਰੇ ਕੱਲ ਕਰਾਂਗੇ ਤਿਆਰ ਹੋ
CPU: 27.62602016000028 sec, audio: 10.52 sec, CER: 16.883116883116884, WER: 44.44444444444444
Audio: `out/pa-dialogue-01.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-02 (jon)
Input: ਜੀ ਮੈਡਮ, ਮੈਂ ਤਿਆਰ ਹਾਂ। ਜੇ ਮੇਰਾ ਜਵਾਬ ਗਲਤ ਹੋਵੇ ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਮੈਨੂੰ ਸਮਝਾ ਕੇ ਠੀਕ ਕਰ ਦਿਓ।
Actual readback: ਜੀ ਮੈਡਮ ਮੈ ਤਿਆਰ ਹਾਂ ਜੇ ਮੇਰਾ ਜਵਾਬ ਗ਼ਲਤ ਹੋਵੇ ਤਾਂ ਕਿਰਪਾ ਕਰਕੇ ਮੈਨੂੰ ਸਮਝਾ ਕੇ ਠੀਕ ਕਰ ਦਿਓ
CPU: 17.95113413600029 sec, audio: 6.801875 sec, CER: 3.125, WER: 10.526315789473685
Audio: `out/pa-dialogue-02.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-03 (nina)
Input: ਪਹਿਲਾਂ ਦੱਸੋ, ਸਮੁੰਦਰ ਦਾ ਪਾਣੀ ਗਰਮ ਹੋਣ ਉੱਤੇ ਬੱਦਲ ਬਣਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਕਿਵੇਂ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ?
Actual readback: ਪਹਿਲਾਂ ਦੱ0ੋ ਸਮੁੰਦਰ ਦਾ ਪਾਣੀ ਗਰਮ ਹੋਣ ਉੱਤੇ ਬੱਦਲ ਬਣਨ ਦੀ ਪ੍ਰਕਰਿਆ ਕਿਵੇਂ ਸ਼ੁਰੂ ਹੁੰਦੀ ਹੈ
CPU: 15.966979328999969 sec, audio: 6.16 sec, CER: 3.0303030303030303, WER: 12.5
Audio: `out/pa-dialogue-03.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-04 (jon)
Input: ਸੂਰਜ ਪਾਣੀ ਨੂੰ ਗਰਮ ਕਰਦਾ ਹੈ। ਪਾਣੀ ਭਾਫ਼ ਬਣ ਕੇ ਉੱਪਰ ਉੱਠਦਾ ਹੈ ਅਤੇ ਹਵਾ ਵਿੱਚ ਫੈਲ ਜਾਂਦਾ ਹੈ।
Actual readback: ਸੂਰਚ ਪਾਣੀ ਨੂੰ ਗਰਮ ਕਰਦਾ ਹੈ ਪਾਣੀ ਭਾਫ਼ ਬਣ ਕੇ ਉੱਪਰ ਉੱਠਦਾ ਹੈ ਅਤੇ ਹਵਾ ਵਿਚ ਫੈਲ ਜਾਂਦਾ ਹੈ
CPU: 18.11545773099988 sec, audio: 6.98 sec, CER: 3.1746031746031744, WER: 10.526315789473685
Audio: `out/pa-dialogue-04.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-05 (nina)
Input: ਬਿਲਕੁਲ। ਉੱਚਾਈ ਉੱਤੇ ਭਾਫ਼ ਠੰਢੀ ਹੋ ਕੇ ਛੋਟੀਆਂ ਬੂੰਦਾਂ ਬਣ ਜਾਂਦੀ ਹੈ। ਇਨ੍ਹਾਂ ਬੂੰਦਾਂ ਤੋਂ ਬੱਦਲ ਬਣਦੇ ਹਨ।
Actual readback: ਬਿਲਕੁਲ ਉਹ ਚਾਈ ਉੱਤੇ ਭਾਫ਼ ਠੰਡੀ ਹੋ ਕੇ ਛੋਟੀਆਂ ਬੂਂਦਾਂ ਬਣ ਜਾਂਦੀ ਹੈ ਇਨ੍ਹਾਂ ਬੂਂਦਾਂ ਤੋਂ ਬੱਦਲ ਬਣਦੇ ਹਨ
CPU: 22.16322091399934 sec, audio: 8.44 sec, CER: 5.47945205479452, WER: 27.77777777777778
Audio: `out/pa-dialogue-05.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-06 (jon)
Input: ਹੁਣ ਗਣਿਤ ਦਾ ਸਵਾਲ ਪੁੱਛੋ। ਮੈਨੂੰ ਦਸ਼ਮਲਵ ਅੰਕਾਂ ਵਿੱਚ ਕਦੇ ਕਦੇ ਗਲਤੀ ਹੋ ਜਾਂਦੀ ਹੈ।
Actual readback: ਹਣ ਗਣਤ ਦਾ ਸਵਾਪੱਛੋ ਮੈਨੂੰ ਦਸ਼ਮਲਵ ਅੰਕਾਂ ਵਿਚ ਕਦੇ-ਕਦੇ ਗ਼ਲਤੀ ਹੋ ਜਾਂਦੀ ਹੈ
CPU: 16.00552543899994 sec, audio: 5.836041666666667 sec, CER: 10.526315789473685, WER: 40.0
Audio: `out/pa-dialogue-06.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-07 (nina)
Input: ਇੱਕ ਮਸ਼ੀਨ ਦੀ ਸਹਿਣਸ਼ੀਲਤਾ 0.003 ਮਿਲੀਮੀਟਰ ਹੈ। ਕੀ ਇਹ 0.03 ਮਿਲੀਮੀਟਰ ਦੇ ਬਰਾਬਰ ਹੈ?
Actual readback: ਇਕ ਮਸ਼ੀਨ ਦੀ ਸੈਣ ਸ਼ੀਲਤਾ ਸਿਫਰ ਪੋਇਂਟ ਸਿਫਰ ਸਿਫਰ ਸਿਫਰ 3 ਮਲੀਮੀਰ ਹੈ ਕੀ ਐਸ ਸਿਫ਼ਰ ਪੋਇਂਟ ਸਿਫਰ 3 ਮਿਲੀਮੀਰ ਦੇ ਬਰਾਬਰ ਹੈ
CPU: 26.216878247000295 sec, audio: 10.58 sec, CER: 72.41379310344827, WER: 100.0
Audio: `out/pa-dialogue-07.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-08 (jon)
Input: ਮੈਨੂੰ ਲੱਗਦਾ ਹੈ ਕਿ ਦੋਵੇਂ ਬਰਾਬਰ ਹਨ, ਕਿਉਂਕਿ ਦੋਵਾਂ ਵਿੱਚ ਤਿੰਨ ਦਾ ਅੰਕ ਹੈ।
Actual readback: ਮੈਨੂੰ ਲੱਗਦਾ ਹੈ ਕਿ ਦੋਵੇਂ ਬਰਾਬਰ ਹਨ ਕਿਉਂਕਿ ਦੋਵਾਂ ਵਿਚ ਤਿੰਨ ਦਾ ਅੰਖ ਹੈ
CPU: 13.586037053999917 sec, audio: 4.841625 sec, CER: 3.8461538461538463, WER: 14.285714285714286
Audio: `out/pa-dialogue-08.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-09 (nina)
Input: ਨਹੀਂ। ਪਹਿਲੀ ਗਿਣਤੀ ਤਿੰਨ ਹਜ਼ਾਰਵੇਂ ਹਿੱਸੇ ਦੀ ਹੈ। ਦੂਜੀ ਤਿੰਨ ਸੌਵੇਂ ਹਿੱਸੇ ਦੀ ਹੈ, ਯਾਨੀ ਦਸ ਗੁਣਾ ਵੱਡੀ।
Actual readback: ਨਹੀਂ ਪਹਿਲੀ ਕਿਣਤੀ 3ਿਨ ਹਜ਼ ਵੇਂ ਹਿੱਸੇ ਦੀ ਹੈ ਦੂਜੀ ਤਿੰਨ ਸੌਵੇਂ ਹਿੱਸੇ ਦੀ ਹੈ ਯਾਨੀ ਦਸ ਗੁਣਾਵੱਟੀ
CPU: 21.715771221000068 sec, audio: 8.36 sec, CER: 8.450704225352112, WER: 33.333333333333336
Audio: `out/pa-dialogue-09.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-10 (jon)
Input: ਹੁਣ ਸਮਝ ਆ ਗਈ। ਮੈਨੂੰ ਦਸ਼ਮਲਵ ਤੋਂ ਬਾਅਦ ਅੰਕਾਂ ਦੀ ਥਾਂ ਧਿਆਨ ਨਾਲ ਦੇਖਣੀ ਚਾਹੀਦੀ ਹੈ।
Actual readback: ਹੁਣ ਸਮਝ ਆ ਗਈ ਮੈਨੂੰ ਦਸ਼ਮਲਫ਼ ਤੋਂ ਬਾਅਦ ਅੰਕਾਂ ਦੀ ਥਾਂ ਧਿਆਨ ਨਾਲ ਦੇਖਣੀ ਚਾਹੀਦੀ ਹੈ
CPU: 16.83766443100012 sec, audio: 6.080708333333333 sec, CER: 3.508771929824561, WER: 6.25
Audio: `out/pa-dialogue-10.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-11 (nina)
Input: ਠੀਕ ਹੈ। ਹੁਣ ਇੱਕ ਕਹਾਣੀ ਸੋਚੋ। ਅੱਧੀ ਰਾਤ ਨੂੰ ਇੱਕ ਪੁਰਾਣੀ ਪ੍ਰਯੋਗਸ਼ਾਲਾ ਵਿੱਚ ਬਿਨਾਂ ਕਿਸੇ ਦੇ ਛੂਹੇ ਘੰਟੀ ਵੱਜਣ ਲੱਗੀ।
Actual readback: ਠੀਕ ਹੈ ਹੁਣ ਇੱਕ ਕਹਾਣੀ ਸੋਚੋ ਅਧੀ ਰਾਤ ਨੂੰ ਇਕ ਪੁਰਾਣੀ ਪ੍ਰਯੋਗਸ਼ਾਲਾਂ ਵਿਚ ਬਿਨਾਂ ਕਿਸੇ ਦੇ ਛੂਹੇ ਖੰਟੀ ਵਜਣ ਲੱਗੀ
CPU: 22.668392881999807 sec, audio: 8.44 sec, CER: 7.407407407407407, WER: 30.0
Audio: `out/pa-dialogue-11.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-12 (jon)
Input: ਵਿਗਿਆਨੀ ਨੇ ਡਰਨ ਦੀ ਬਜਾਏ ਦਰਵਾਜ਼ਾ ਖੋਲ੍ਹਿਆ ਅਤੇ ਦੇਖਿਆ ਕਿ ਤੇਜ਼ ਹਵਾ ਇੱਕ ਢਿੱਲੀ ਤਾਰ ਨੂੰ ਹਿਲਾ ਰਹੀ ਸੀ।
Actual readback: ਵਿਗਿਆਨੀ ਨੇ ਡਰਨ ਦੀ ਬਜਾਇ ਦਰਵਾਜ਼ਾ ਖੋਲਿਆ ਅਤੇ ਦੇਖਿਆ ਕਿ ਤੇਜ਼ ਹਵਾ ਇਕ ਢਿੱਲੀ ਤਾਰ ਨੂੰ ਹਿਲਾ ਰਹੀ ਸੀ
CPU: 20.238395673000014 sec, audio: 7.12 sec, CER: 5.555555555555555, WER: 15.789473684210526
Audio: `out/pa-dialogue-12.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-13 (nina)
Input: ਬਹੁਤ ਵਧੀਆ। ਕਿਸੇ ਅਜੀਬ ਘਟਨਾ ਨੂੰ ਦੇਖ ਕੇ ਸਾਨੂੰ ਪਹਿਲਾਂ ਸਬੂਤ ਲੱਭਣੇ ਚਾਹੀਦੇ ਹਨ, ਤੁਰੰਤ ਨਤੀਜਾ ਨਹੀਂ ਕੱਢਣਾ ਚਾਹੀਦਾ।
Actual readback: ਬਹੁਤ ਵਧੀਆ ਕਿਸੇ ਅਜੀਬ ਘਟਨਾਂ ਨੂੰ ਦੇਖ ਕੇ ਸਾਨੂੰ ਪਹਿਲਾਂ ਸਬੂਤ ਲੱਬਣੇ ਚਾਹੀਦੇ ਹਨ ਤੁਰੰਤ ਨਤੀਜਾ ਨਹੀਂ ਕੱਢਣਾ ਚਾਹੀਦਾ
CPU: 22.65997604300037 sec, audio: 8.34 sec, CER: 2.4691358024691357, WER: 10.526315789473685
Audio: `out/pa-dialogue-13.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-14 (jon)
Input: ਹਾਂ, ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਇਤਿਹਾਸ ਪੜ੍ਹਦੇ ਸਮੇਂ ਵੀ ਸਾਨੂੰ ਤਾਰੀਖ ਅਤੇ ਸਰੋਤ ਦੀ ਜਾਂਚ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ।
Actual readback: ਹਾਂ ਅਤੇ ਇਸੇ ਤਰ੍ਹਾਂ ਇਤਿਹਾਸ ਪੜ੍ਹਦੇ ਸਮੇਂ ਵੀ ਸਾਨੂੰ ਤਾਰੀਖ਼ ਅਤੇ ਸੁਰੋਧ ਦੀ ਜਾਂਚ ਕਰਨੀ ਚਾਹੀਦੀ ਹੈ
CPU: 18.846132707999914 sec, audio: 6.8 sec, CER: 4.411764705882353, WER: 11.764705882352942
Audio: `out/pa-dialogue-14.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-15 (nina)
Input: ਸਾਡੀ ਅਗਲੀ ਕਲਾਸ ਵੀਰਵਾਰ, 28 ਦਸੰਬਰ ਨੂੰ ਸਵੇਰੇ 7:15 ਵਜੇ ਹੈ। ਕਿਰਪਾ ਕਰਕੇ ਸਮਾਂ ਲਿਖ ਲਓ।
Actual readback: ਸਾਡੀ ਅਗਲੀ ਕਲਾਸ ਵੀਰਵਾਰ 88ਈ ਦਸੰਬਰ ਨੂੰ ਸਵੇਰੇ ਸਥ ਵਜੇ ਹੈ ਕਿਰਪਾ ਕਰਕੇ ਸਮਾਂ ਲਿਖਲਓ
CPU: 18.392998868000177 sec, audio: 6.74 sec, CER: 8.474576271186441, WER: 29.41176470588235
Audio: `out/pa-dialogue-15.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-16 (jon)
Input: ਮੈਂ ਲਿਖ ਲਿਆ ਹੈ। ਧੰਨਵਾਦ ਮੈਡਮ, ਅੱਜ ਮੈਨੂੰ ਵਿਗਿਆਨ ਅਤੇ ਗਣਿਤ ਦੋਵੇਂ ਹੋਰ ਚੰਗੀ ਤਰ੍ਹਾਂ ਸਮਝ ਆਏ।
Actual readback: ਮੈਂ ਲਿਖ ਲਿਆ ਹੈ ਧਨਵਾਦ ਮੈਡਮ ਅੱਜ ਮੈਨੂੰ ਵਿਗਿਆਨ ਅਤੇ ਗਣੇ ਤੋਵੇਂ ਹੋਰ ਚੰਗੀ ਤਰ੍ਹਾਂ ਸਮਝ ਆਏ
CPU: 19.39853755000013 sec, audio: 7.09425 sec, CER: 4.615384615384615, WER: 17.647058823529413
Audio: `out/pa-dialogue-16.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-17 (nina)
Input: ਚੰਗਾ ਕੰਮ। ਘਰ ਜਾ ਕੇ ਬੱਦਲ ਬਣਨ ਦੀ ਪ੍ਰਕਿਰਿਆ ਆਪਣੇ ਸ਼ਬਦਾਂ ਵਿੱਚ ਸਮਝਾਉਣਾ ਅਤੇ ਇੱਕ ਛੋਟੀ ਕਹਾਣੀ ਲਿਖਣਾ।
Actual readback: ਚੰਗਾ ਕਮ ਕਰਜਾ ਕੇ ਬੱਦਲ ਬਣਨ ਦੀ ਪ੍ਰਕੀਰਿਆ ਆਪਣੇ ਸ਼ਬਦਾਂ ਵਿੱਚ ਸਮਝਾਉਣਾ ਅਤੇ ਇਕ ਛੋਟੀ ਕਹਾਣੀ ਲਿਖਣਾ
CPU: 22.42180340100049 sec, audio: 8.18 sec, CER: 5.633802816901408, WER: 27.77777777777778
Audio: `out/pa-dialogue-17.wav`

### Libra TTS native BF16/FP32 CPU — pa-dialogue-18 (jon)
Input: ਜ਼ਰੂਰ। ਮੈਂ ਅਭਿਆਸ ਕਰਾਂਗਾ ਅਤੇ ਅਗਲੀ ਕਲਾਸ ਵਿੱਚ ਆਪਣੀ ਕਹਾਣੀ ਸੁਣਾਵਾਂਗਾ। ਫਿਰ ਮਿਲਾਂਗੇ।
Actual readback: ਜ਼ਰੂਰ ਮੈਂ ਅਬਿਆਸ ਕਰਾਂਗਾ ਅਤੇ ਅਗਲੀ ਕਲਾਸ ਵਿਚ ਆਪਣੀ ਕਹਾਣੀ ਸੁਣਾਵਾਂਗਾ ਫਿਰ ਮਿਲਾਂਗੇ
CPU: 19.212953944999754 sec, audio: 7.08 sec, CER: 3.225806451612903, WER: 15.384615384615385
Audio: `out/pa-dialogue-18.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-01 (nina)
Input: صبح بخیر، آرو۔ آج ہم سائنس، ریاضی، تاریخ اور روزمرہ کی انگریزی کے بارے میں بات کریں گے۔ تیار ہو؟
Actual readback: سبا بخیر آرو آج ہم سائنس ریازی تاریخ اور روزمرا کی انگریزی کے بارے میں بات کریں گے تیار ہو
CPU: 25.62163039500001 sec, audio: 9.56 sec, CER: 5.633802816901408, WER: 15.0
Audio: `out/ur-dialogue-01.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-02 (jon)
Input: جی میڈم، میں تیار ہوں۔ اگر میرا جواب غلط ہو تو براہ کرم سمجھا کر میری اصلاح کر دیجیے۔
Actual readback: جی میڈم میں تیار ہوں اگر میرا جواب غلط ہو تو براہ کرم سمجھا کرم میری اصلاح کر دی جئے
CPU: 21.173035811999853 sec, audio: 7.38 sec, CER: 3.125, WER: 15.789473684210526
Audio: `out/ur-dialogue-02.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-03 (nina)
Input: پہلے بتاؤ، سمندر کا پانی گرم ہونے پر بادل بننے کا عمل کیسے شروع ہوتا ہے؟
Actual readback: पहले बताओ समंदर का पानी गर्म होने पर बादल बनने का अमल कैसे शुरूع होता है
CPU: 17.41188145499973 sec, audio: 6.115166666666667 sec, CER: 101.81818181818181, WER: 100.0
Audio: `out/ur-dialogue-03.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-04 (jon)
Input: سورج پانی کو گرم کرتا ہے۔ پانی بھاپ بن کر اوپر اٹھتا ہے اور ہوا میں پھیل جاتا ہے۔
Actual readback: सूरज पानी को गर्म करता है पानी भाप बनकर ऊपर उठता है और हवा में फैल जाता है
CPU: 17.298533411000335 sec, audio: 6.605375 sec, CER: 100.0, WER: 100.0
Audio: `out/ur-dialogue-04.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-05 (nina)
Input: بالکل درست۔ بلندی پر بھاپ ٹھنڈی ہو کر چھوٹے قطروں میں بدل جاتی ہے۔ انہی قطروں سے بادل بنتے ہیں۔
Actual readback: بالکل درست بلندی پر بھاپ ٹھنڈی ہوکر چھوٹے قطروں میں بدل جاتی ہے انہی قطروں سے بادل بنتے ہیں
CPU: 24.675366545000088 sec, audio: 9.142916666666666 sec, CER: 0.0, WER: 10.0
Audio: `out/ur-dialogue-05.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-06 (jon)
Input: اب ریاضی کا سوال پوچھیے۔ اعشاری نمبروں میں مجھ سے کبھی کبھی غلطی ہو جاتی ہے۔
Actual readback: ابریازی کاسوا پچ اشاری نمبروں میں مجھ سے کبھی-کبھی غلطی ہو جاتی ہے
CPU: 15.32266546200026 sec, audio: 5.918083333333334 sec, CER: 11.864406779661017, WER: 37.5
Audio: `out/ur-dialogue-06.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-07 (nina)
Input: ایک مشین میں برداشت کی حد 0.003 ملی میٹر ہے۔ کیا یہ 0.03 ملی میٹر کے برابر ہے؟
Actual readback: ایک مشین میں برداشت کی ہد سفر ایشاریا سفر صفر صفر 3 ملیمیٹر ہے کیا یہ صفر آشاا سفر 3 ملیمیٹر کے برابر ہے
CPU: 26.312728425999467 sec, audio: 10.34 sec, CER: 52.63157894736842, WER: 65.0
Audio: `out/ur-dialogue-07.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-08 (jon)
Input: مجھے لگتا ہے دونوں برابر ہیں، کیونکہ دونوں میں تین کا ہندسہ ہے۔
Actual readback: मुझे लगता है दोनों बराबर हैं क्योंकि दोनों में तीन का हिंसा है
CPU: 12.930802767999921 sec, audio: 4.64 sec, CER: 102.04081632653062, WER: 100.0
Audio: `out/ur-dialogue-08.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-09 (nina)
Input: نہیں۔ پہلی عدد تین ہزارویں حصے کی ہے، دوسری تین سوویں حصے کی ہے، یعنی دس گنا بڑی۔
Actual readback: نہیں پہلی عدد 3ی ہزار میں حصے کی ہے دوسری 3ین 1میں حصے کی ہے یعنی 1س گنابڑی
CPU: 22.523883855999884 sec, audio: 8.18 sec, CER: 13.333333333333334, WER: 44.44444444444444
Audio: `out/ur-dialogue-09.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-10 (jon)
Input: اب سمجھ آگیا۔ مجھے اعشاری نقطے کے بعد ہندسوں کی جگہ غور سے دیکھنی چاہیے۔
Actual readback: अब समझ ा मुझे आशारी नुक्ते के बाद हिंसों की जगह ग़ोर से देखनी चाहिए
CPU: 17.60441219400036 sec, audio: 6.363208333333334 sec, CER: 100.0, WER: 100.0
Audio: `out/ur-dialogue-10.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-11 (nina)
Input: ٹھیک ہے۔ اب ایک کہانی سوچو۔ آدھی رات کو ایک پرانی تجربہ گاہ میں کسی کے چھوئے بغیر گھنٹی بجنے لگی۔
Actual readback: ठीक है अब एक कहानी सोचो आधी रात को اएक पुरानी तजरबा गाह में किसी के छुए बغ़ैर घंटी बचने लगी
CPU: 24.29446739499963 sec, audio: 8.867916666666666 sec, CER: 97.29729729729729, WER: 100.0
Audio: `out/ur-dialogue-11.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-12 (jon)
Input: سائنس دان نے ڈرنے کی بجائے دروازہ کھولا اور دیکھا کہ تیز ہوا ایک ڈھیلی تار کو ہلا رہی تھی۔
Actual readback: سائنسدان نے ڈڑنے کی بجایے دروازہ کھولا اور دیکھا کہ تیز ہوا ایک ڈھیلی تار کو حلا رہی تھی
CPU: 20.020609451999917 sec, audio: 6.9845 sec, CER: 4.285714285714286, WER: 25.0
Audio: `out/ur-dialogue-12.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-13 (nina)
Input: بہت خوب۔ کوئی عجیب واقعہ دیکھ کر ہمیں پہلے ثبوت تلاش کرنا چاہیے، فوراً نتیجہ نہیں نکالنا چاہیے۔
Actual readback: بہت خوب کوئی اجیب واقعہ دیکھ کر ہمیں پہلے صبوط تلاش کرنا چاہیے فارن نتیجہ نہیں نکالنا چاہیے
CPU: 23.401158222000504 sec, audio: 8.66 sec, CER: 8.0, WER: 16.666666666666668
Audio: `out/ur-dialogue-13.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-14 (jon)
Input: جی ہاں، اسی طرح تاریخ پڑھتے وقت ہمیں تاریخوں اور معلومات کے ذرائع کی جانچ کرنی چاہیے۔
Actual readback: جی ہاں اسی طرح تاریخ پڑھتے وقت ہمیں تاریخوں اور معلومات کے ذراعئی کی جانچ کرنی چاہیے
CPU: 18.81579359100033 sec, audio: 7.06125 sec, CER: 2.985074626865672, WER: 5.882352941176471
Audio: `out/ur-dialogue-14.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-15 (nina)
Input: ہماری اگلی کلاس جمعرات، 28 دسمبر کو صبح 7:15 بجے ہے۔ براہ کرم وقت لکھ لو۔
Actual readback: हमारी अगली क्लास जमहरात 8ायस दसंबर को सु7ा बजे है ब्राहकर्म वक्त लिखलो
CPU: 18.68946594999943 sec, audio: 7.070333333333333 sec, CER: 103.70370370370371, WER: 100.0
Audio: `out/ur-dialogue-15.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-16 (jon)
Input: میں نے لکھ لیا ہے۔ شکریہ میڈم، آج مجھے سائنس اور ریاضی دونوں زیادہ واضح طور پر سمجھ آگئے۔
Actual readback: मैं नے लखھ लियا है शुकरिया मेڈम आज मुझھे सायंस और रیयाज़ी दوनوं ज़्यादہ वाज़े तौर पर समझ आ गए
CPU: 21.788389015000575 sec, audio: 7.67725 sec, CER: 98.52941176470588, WER: 105.26315789473684
Audio: `out/ur-dialogue-16.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-17 (nina)
Input: اچھا کام۔ گھر جا کر بادل بننے کا عمل اپنے الفاظ میں سمجھانا اور ایک مختصر کہانی لکھنا۔
Actual readback: اچھا کام گھر جاکر بعدل بننے کا عمل اپنے الفاظ میں سمجھانا اور ایک مختصر کہا نی لکھنا
CPU: 21.166287701999863 sec, audio: 7.793875 sec, CER: 1.492537313432836, WER: 27.77777777777778
Audio: `out/ur-dialogue-17.wav`

### Libra TTS native BF16/FP32 CPU — ur-dialogue-18 (jon)
Input: ضرور۔ میں مشق کروں گا اور اگلی کلاس میں اپنی کہانی سناؤں گا۔ پھر ملیں گے۔
Actual readback: ज़रू मैं मश्क करोंगा और अगली क्लास में अपनी कहानी सुनाओगा फिर मिलेंगे
CPU: 17.998006267000164 sec, audio: 6.805458333333333 sec, CER: 103.63636363636364, WER: 100.0
Audio: `out/ur-dialogue-18.wav`

### Phonon 40M Q8 CPU — en-dialogue-01 (Maeve)
Input: Good morning, Aarav. Today we will talk about science, mathematics, history, and everyday English. Are you ready?
Actual readback: good morning arav today we will talk about science mathematics history and everyday english are you ready
CPU: 1.3157610480002404 sec, audio: 7.6 sec, CER: 1.1111111111111112, WER: 5.882352941176471
Audio: `phonon/en-dialogue-01.wav`

### Phonon 40M Q8 CPU — en-dialogue-02 (Easton)
Input: Yes, ma’am, I am ready. If my answer is wrong, please explain it and correct me.
Actual readback: yes ma'am i am ready if my answer is wrong please explain it and correct me
CPU: 0.9272925149998628 sec, audio: 5.28 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-02.wav`

### Phonon 40M Q8 CPU — en-dialogue-03 (Maeve)
Input: First tell me: how does the process of forming clouds begin when seawater warms up?
Actual readback: first tell me how does the process of forming clouds begin when seawater warms up
CPU: 0.8633996419998766 sec, audio: 5.36 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-03.wav`

### Phonon 40M Q8 CPU — en-dialogue-04 (Easton)
Input: The sun heats the water. Water turns into vapor, rises, and spreads through the air.
Actual readback: the sun heats the water water turns into vapor rises and spreads through the air
CPU: 0.8664596369999344 sec, audio: 5.2 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-04.wav`

### Phonon 40M Q8 CPU — en-dialogue-05 (Maeve)
Input: Exactly. Higher up, the vapor cools into tiny droplets. Those droplets come together to form clouds.
Actual readback: exactly higher up the vapor cools into tiny droplets those droplets come together to form clouds
CPU: 1.0634616849997656 sec, audio: 6.8 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-05.wav`

### Phonon 40M Q8 CPU — en-dialogue-06 (Easton)
Input: Now ask me a math question. Sometimes I make mistakes with decimal numbers.
Actual readback: now ask me a math question sometimes i make mistakes with desimal numbers
CPU: 0.6927963649995945 sec, audio: 4.4 sec, CER: 1.639344262295082, WER: 7.6923076923076925
Audio: `phonon/en-dialogue-06.wav`

### Phonon 40M Q8 CPU — en-dialogue-07 (Maeve)
Input: A machine has a tolerance of 0.003 millimeters. Is that equal to 0.03 millimeters?
Actual readback: a machine has a tolerance of 0.ot o pan nulamets is that equal to 0.o o3 minameters
CPU: 1.1166674459996102 sec, audio: 6.96 sec, CER: 24.615384615384617, WER: 43.75
Audio: `phonon/en-dialogue-07.wav`

### Phonon 40M Q8 CPU — en-dialogue-08 (Easton)
Input: I think they are equal, because both contain the digit three.
Actual readback: i think they are equal because both contain the digit 3h
CPU: 0.5516149189998032 sec, audio: 3.52 sec, CER: 8.16326530612245, WER: 9.090909090909092
Audio: `phonon/en-dialogue-08.wav`

### Phonon 40M Q8 CPU — en-dialogue-09 (Maeve)
Input: No. The first number is three thousandths. The second is three hundredths, which is ten times larger.
Actual readback: no the first number is three thousands the second is tree hundreds which is ten times larger
CPU: 0.9932878899999196 sec, audio: 6.4 sec, CER: 6.172839506172839, WER: 17.647058823529413
Audio: `phonon/en-dialogue-09.wav`

### Phonon 40M Q8 CPU — en-dialogue-10 (Easton)
Input: Now I understand. I should pay close attention to the positions of the digits after the decimal point.
Actual readback: now i understand i should pay close attention to the positions of the digits after the decimal point
CPU: 0.8303563919998851 sec, audio: 5.36 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-10.wav`

### Phonon 40M Q8 CPU — en-dialogue-11 (Maeve)
Input: Good. Now imagine a story. At midnight, a bell began ringing in an old laboratory without anyone touching it.
Actual readback: good now imagine a story at midnight a bell began ringing in an old laboratory without anyone touching it
CPU: 1.5023509900001955 sec, audio: 7.36 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-11.wav`

### Phonon 40M Q8 CPU — en-dialogue-12 (Easton)
Input: Instead of getting scared, the scientist opened the door and saw that a strong wind was moving a loose wire.
Actual readback: instead of getting scared the sciencist opened the door and saw that a strong wind was moving a loose wire
CPU: 0.8837833359998513 sec, audio: 5.44 sec, CER: 1.1494252873563218, WER: 5.0
Audio: `phonon/en-dialogue-12.wav`

### Phonon 40M Q8 CPU — en-dialogue-13 (Maeve)
Input: Very good. When we see a strange event, we should look for evidence first, not jump to a conclusion.
Actual readback: very good when we see a strange event we should look for evidence first not jump to a conclusion
CPU: 1.007480749000024 sec, audio: 6.32 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-13.wav`

### Phonon 40M Q8 CPU — en-dialogue-14 (Easton)
Input: Yes, and in the same way, when studying history, we need to check dates and sources.
Actual readback: yes and in the same way when studying history we need to check dates and sources
CPU: 0.785633677000078 sec, audio: 4.96 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-14.wav`

### Phonon 40M Q8 CPU — en-dialogue-15 (Maeve)
Input: Our next class is on Thursday, December 28, at 7:15 in the morning. Please write down the time.
Actual readback: our next class is on thursday december t8 at 715 in the morning please rite down the time
CPU: 1.1372469110001475 sec, audio: 7.52 sec, CER: 2.73972602739726, WER: 21.05263157894737
Audio: `phonon/en-dialogue-15.wav`

### Phonon 40M Q8 CPU — en-dialogue-16 (Easton)
Input: I wrote it down. Thank you, ma’am. Today I understood both science and mathematics more clearly.
Actual readback: i wrote it down thank you ma'am today i understood both science and mathematics more clearly
CPU: 0.8929492659999596 sec, audio: 5.52 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-16.wav`

### Phonon 40M Q8 CPU — en-dialogue-17 (Maeve)
Input: Good work. At home, explain cloud formation in your own words and write a short story.
Actual readback: good work at home explain cloud formation in your own words and write a short story
CPU: 0.9127511299998332 sec, audio: 6.08 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-17.wav`

### Phonon 40M Q8 CPU — en-dialogue-18 (Easton)
Input: Of course. I will practice and tell you my story in our next class. See you then.
Actual readback: of course i will practice and tell you my story in our next class see you then
CPU: 0.7186203999999634 sec, audio: 5.12 sec, CER: 0.0, WER: 0.0
Audio: `phonon/en-dialogue-18.wav`

### Phonon 40M Q8 CPU — hi-dialogue-01 (Maeve)
Input: सुप्रभात, आरव। आज हम विज्ञान, गणित, इतिहास और रोज़मर्रा की अंग्रेज़ी के बारे में बात करेंगे। तैयार हो?
Actual readback: सुप्रभात आरव आज हम विज्ञान गनित इतिहास और रोज़ मर्रा की अंग्रेज़ी के बारे में बात करेंगे तैयार हो
CPU: 1.2492146630002026 sec, audio: 7.68 sec, CER: 1.2658227848101267, WER: 16.666666666666668
Audio: `phonon/hi-dialogue-01.wav`

### Phonon 40M Q8 CPU — hi-dialogue-02 (Easton)
Input: जी मैडम, मैं तैयार हूँ। अगर मेरा जवाब गलत हो, तो कृपया मुझे समझाकर ठीक कर दीजिए।
Actual readback: जी मैडम मैं तैयार हूँ अगर मेरा जवाब गलत हो तो कृपया मुझे समझाकर ठीक कर दीजिए
CPU: 0.9206087930001559 sec, audio: 5.36 sec, CER: 0.0, WER: 0.0
Audio: `phonon/hi-dialogue-02.wav`

### Phonon 40M Q8 CPU — hi-dialogue-03 (Maeve)
Input: पहले बताओ, समुद्र का पानी गर्म होने पर बादल बनने की प्रक्रिया कैसे शुरू होती है?
Actual readback: पेहले बताओ समुद्र का पानी गर्म होने पर बादल बनने की प्रक्रिया कैसे शुरू होती है
CPU: 0.8200278809999872 sec, audio: 5.2 sec, CER: 1.5873015873015872, WER: 6.25
Audio: `phonon/hi-dialogue-03.wav`

### Phonon 40M Q8 CPU — hi-dialogue-04 (Easton)
Input: सूरज पानी को गर्म करता है। पानी भाप बनकर ऊपर उठता है और हवा में फैल जाता है।
Actual readback: सूरज पानी को गर्म करता है पानी भाब बनकर ऊपर उठता है और हवा में फैल जाता है
CPU: 0.779888339000081 sec, audio: 5.36 sec, CER: 1.7543859649122806, WER: 5.555555555555555
Audio: `phonon/hi-dialogue-04.wav`

### Phonon 40M Q8 CPU — hi-dialogue-05 (Maeve)
Input: बिल्कुल। ऊँचाई पर भाप ठंडी होकर छोटी बूंदों में बदलती है। इन्हीं बूंदों से बादल बनते हैं।
Actual readback: بلکل ऊنچائی پر भھاپ ٹھنडی ہو کر چھوٹی بूندوں میں بدلتی ہै ان्ہی بूندوں سے بادل بنتے ہیں
CPU: 1.0079931789996408 sec, audio: 6.32 sec, CER: 94.28571428571429, WER: 105.88235294117646
Audio: `phonon/hi-dialogue-05.wav`

### Phonon 40M Q8 CPU — hi-dialogue-06 (Easton)
Input: अब गणित पूछिए। मुझे दशमलव संख्याओं में कभी कभी गलती हो जाती है।
Actual readback: अब गणित पूछिए मुझे 1शमल संख्याओं में कभी-कभी गलती हो जाती है
CPU: 0.6223736729998564 sec, audio: 4.16 sec, CER: 4.081632653061225, WER: 7.6923076923076925
Audio: `phonon/hi-dialogue-06.wav`

### Phonon 40M Q8 CPU — hi-dialogue-07 (Maeve)
Input: एक मशीन में सहनशीलता 0.003 मिलीमीटर है। क्या यह 0.03 मिलीमीटर के बराबर है?
Actual readback: ایک مشین میं سن شیلتا شن1م شن شن چ ملیمیٹر ہے کیا یا شن1م شن 3 ملیمیٹر کے برابر ہے
CPU: 1.1461297440000635 sec, audio: 7.76 sec, CER: 108.7719298245614, WER: 125.0
Audio: `phonon/hi-dialogue-07.wav`

### Phonon 40M Q8 CPU — hi-dialogue-08 (Easton)
Input: मुझे लगता है कि दोनों बराबर हैं, क्योंकि दोनों में तीन का अंक है।
Actual readback: मुझे लगता है कि दोनों बराबर हैं क्योंकि दोनों में तीन का अंख है
CPU: 0.6133033030000661 sec, audio: 3.84 sec, CER: 2.0, WER: 7.142857142857143
Audio: `phonon/hi-dialogue-08.wav`

### Phonon 40M Q8 CPU — hi-dialogue-09 (Maeve)
Input: नहीं। पहली संख्या तीन हजारवें हिस्से की है। दूसरी तीन सौवें हिस्से की है, यानी दस गुना बड़ी।
Actual readback: नहीं पहली संख्या 300ें हिस्से की है दूसरी 37 हिस्से की है यानी 10 गुनाबड़ी
CPU: 1.0385894400001234 sec, audio: 6.56 sec, CER: 25.35211267605634, WER: 38.888888888888886
Audio: `phonon/hi-dialogue-09.wav`

### Phonon 40M Q8 CPU — hi-dialogue-10 (Easton)
Input: अब समझ आया। मुझे दशमलव के बाद अंकों की जगह ध्यान से देखनी चाहिए।
Actual readback: अब समझ आया मुझे दशमलव के बाद अंकों की जगह ध्यान से देखनी चाहिए
CPU: 0.6246704109998973 sec, audio: 4.24 sec, CER: 0.0, WER: 0.0
Audio: `phonon/hi-dialogue-10.wav`

### Phonon 40M Q8 CPU — hi-dialogue-11 (Maeve)
Input: ठीक है। अब एक कहानी सोचो। आधी रात को एक पुरानी प्रयोगशाला में बिना किसी के छुए घंटी बजने लगी।
Actual readback: ठीक है अब एक कहानी सोचो आधी रात को एक पुरानी प्रयोग शाला में बिना किसी के छुए घंटी बजने लगी
CPU: 0.9119191479999245 sec, audio: 6.88 sec, CER: 0.0, WER: 10.0
Audio: `phonon/hi-dialogue-11.wav`

### Phonon 40M Q8 CPU — hi-dialogue-12 (Easton)
Input: वैज्ञानिक ने डरने के बजाय दरवाजा खोला और देखा कि तेज हवा एक ढीले तार को हिला रही थी।
Actual readback: वैज्ञानिक ने डरने के बजाए दरवाज़ा खोला और देखा कि तेज़ हवा एक ढीले तार को हिला रही थी
CPU: 0.9059146360000341 sec, audio: 5.92 sec, CER: 4.615384615384615, WER: 15.789473684210526
Audio: `phonon/hi-dialogue-12.wav`

### Phonon 40M Q8 CPU — hi-dialogue-13 (Maeve)
Input: बहुत अच्छा। किसी अजीब घटना को देखकर हमें पहले प्रमाण खोजना चाहिए, न कि तुरंत निष्कर्ष निकालना चाहिए।
Actual readback: बहुत अच्छा किसी अजीब घटना को देखकर हमें पहले प्रमारण खोजना चाहिए ना कि तुरंत निश्कर्श निकालना चाहिए
CPU: 0.948878994000097 sec, audio: 6.96 sec, CER: 5.0, WER: 16.666666666666668
Audio: `phonon/hi-dialogue-13.wav`

### Phonon 40M Q8 CPU — hi-dialogue-14 (Easton)
Input: हाँ, और उसी तरह इतिहास पढ़ते समय भी हमें तारीख और स्रोत की जाँच करनी चाहिए।
Actual readback: हाँ और उसी तरह इतिहास पढ़ते समय भी हमें तारीख और श्रोत की जाँच करनी चाहिए
CPU: 0.726680917000067 sec, audio: 4.8 sec, CER: 1.7241379310344827, WER: 6.25
Audio: `phonon/hi-dialogue-14.wav`

### Phonon 40M Q8 CPU — hi-dialogue-15 (Maeve)
Input: हमारी अगली कक्षा गुरुवार, 28 दिसंबर को सुबह 7:15 बजे है। कृपया समय लिख लो।
Actual readback: हमारी अगी कक्षा गुरुवार 88 दिसंबर को सुभ सवा सा बजे है कृप्यास समय लिखलो
CPU: 0.8548833629997716 sec, audio: 6.0 sec, CER: 17.857142857142858, WER: 50.0
Audio: `phonon/hi-dialogue-15.wav`

### Phonon 40M Q8 CPU — hi-dialogue-16 (Easton)
Input: मैंने लिख लिया। धन्यवाद मैडम, आज मुझे विज्ञान और गणित दोनों ज्यादा स्पष्ट समझ आए।
Actual readback: मैंने लिखलिया धन्यवाद मैडम आज मुझे विज्ञान और गणित दोनों ज़्यादा स्पष्ट समझ आए
CPU: 0.8248678979998658 sec, audio: 5.52 sec, CER: 1.5625, WER: 20.0
Audio: `phonon/hi-dialogue-16.wav`

### Phonon 40M Q8 CPU — hi-dialogue-17 (Maeve)
Input: अच्छा काम। घर जाकर बादल बनने की प्रक्रिया अपने शब्दों में समझाना और एक छोटी कहानी लिखना।
Actual readback: अच्छा काम घर जाकर बादल बनने की प्रक्रिया अपने शब्दों में समझाना और एक छोटी कहानी लिखना
CPU: 0.8144501800002217 sec, audio: 5.84 sec, CER: 0.0, WER: 0.0
Audio: `phonon/hi-dialogue-17.wav`

### Phonon 40M Q8 CPU — hi-dialogue-18 (Easton)
Input: ज़रूर। मैं अभ्यास करूँगा और अगली कक्षा में अपनी कहानी सुनाऊँगा। फिर मिलेंगे।
Actual readback: ज़रूर मैं अभ्यास करूँगा और अगली कक्षा में अपनी कहानी सुनाऊँगा फिर मिलेंगे
CPU: 0.8257857809999223 sec, audio: 4.96 sec, CER: 0.0, WER: 0.0
Audio: `phonon/hi-dialogue-18.wav`

### Phonon 40M Q8 CPU — bn-unsupported-probe (None)
Input: 
Actual readback: N/A
CPU: None sec, audio: None sec, CER: None, WER: None
Result: rejected (ValueError('unsupported language code: bn; expected one of en, fr, de, es, pt, ar, hi, ko, pl, sv, fi, no, it, nl, ja, or none to skip normalization'))