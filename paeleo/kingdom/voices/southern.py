"""Southern: the series' Kokoro voices respelled toward Georgia speech, in the phonemes, not the words.

Kokoro speaks whatever IPA it is given (kokoro_onnx create(..., is_phonemes=True)). espeak-ng gives General American
for the script; the rules below rewrite that IPA into features of inland Southern / Georgia English, documented in the
dialect literature (Thomas, "Rural Southern White Accents"; Labov, Ash & Boberg, Atlas of North American English ch. 18):

  rule              General American -> Southern     example
  PRICE glide loss  aɪ -> aː                          I, line, time, right ("Ah", "lahn")
  MOUTH fronting    aʊ -> æʊ                          down, allow
  FACE lowering     eɪ -> ɛɪ                          make, say
  GOAT fronting     oʊ -> əʊ                          goes, own
  PIN-PEN merger    ɛ before n/m -> ɪ                 ten, then, men ("tin")
  -ing as -in       final unstressed ɪŋ -> ɪn         morning, thinking
  the drawl         stressed æ broken: æ -> æɪə;      hat, can ("ha-yut")
                    stressed ʌ ɔ ɑ lengthened         (round 1 also broke ɛ and ɪ: 'fell' heard as 'fail', dropped)
  r-dropping (old)  ɚ -> ə; ɔːɹ ɑːɹ ɪɹ ɛɹ ʊɹ lose the ɹ  morning, sir, there (older Atlanta speech, non-rhotic)
  tempo             speed x 0.88 (the drawl is slow, not only long)

Three levels: 'light' (PRICE, -in, pin-pen), 'georgia' (all but r-dropping),
'old' (all, non-rhotic). Every rendered line is checked for intelligibility with faster-whisper (word recall).

Usage: python3 southern.py          renders southern/*.m4a and southern/southern.json (+ the reel, southern.mp4)
       python3 southern.py "text"   prints the IPA at each level"""
import os, re, sys, json, wave, subprocess
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H)
sys.path.insert(0, os.path.join(K, 'titles', 'build', 'series'))
import numpy as np
import voice as V
from scipy.signal import resample_poly
SR = V.SR
VOWELS = 'aeiouæɐɑɒɔəɚɛɜɪʊʌ'
VOICELESS = 'ptkfθsʃʧ'


def southern(ipa, level='georgia'):
    s = ipa
    s = re.sub(r'aɪ(?=[^%s]|$)' % VOICELESS, 'aː', s)                   # PRICE: before voiced sounds and at the end
    if level != 'light':                                               # (round 2: not before voiceless ones too: 'like' became 'lock')
        s = s.replace('aʊ', 'æʊ').replace('eɪ', 'ɛɪ').replace('oʊ', 'əʊ')
    s = re.sub(r'ɛ(?=[nm])', 'ɪ', s)                                       # pin-pen
    s = re.sub(r'ɪŋ(?=[\s.,!?;:]|$)', 'ɪn', s)                           # -ing -> -in
    if level in ('georgia', 'old'):
        s = re.sub(r'([ˈ])æ(?![ɪːʊ])', r'\1æɪə', s)                         # the drawl: stressed short vowels break
        # round 2: the breaking of stressed ɛ and ɪ is dropped ('fell' was heard 'fail', 'hill' 'heel')
        s = re.sub(r'([ˈ][^%s\s]*[ʌɔɑ])(?!ː)' % VOWELS, r'\1ː', s)        # and lengthen
    if level == 'old':
        s = s.replace('ɚ', 'ə')
        for a, b in (('ɔːɹ', 'ɔə'), ('ɑːɹ', 'ɑː'), ('ɪɹ', 'ɪə'), ('ɛɹ', 'ɛə'), ('ʊɹ', 'ʊə'), ('ɜːɹ', 'ɜː')):
            s = s.replace(a, b)
        s = re.sub(r'ɹ(?=[\s.,!?;:]|$)', '', s)
    return s


def say(text, voice, speed, level=None):
    k = V.kokoro()
    if level is None:
        a, sr = k.create(text, voice=voice, speed=speed, lang='en-us'); ipa = k.tokenizer.phonemize(text, 'en-us')
    else:
        ipa = southern(k.tokenizer.phonemize(text, 'en-us'), level)
        a, sr = k.create(ipa, voice=voice, speed=speed * .88, lang='en-us', is_phonemes=True)
    a = resample_poly(a.astype(np.float64), SR, sr).astype(np.float32)
    return a / (np.abs(a).max() + 1e-9) * .9, ipa


SCRIPT = [('E', 'Good morning! Allow me. I am a line, a steel line.'), ('V', 'You look like an eel in a hat.'),
          ('E', 'Then I am the Eelman!'), ('E', 'It is the one that broadcasts!'), ('V', 'It looks like a crane.'),
          ('V', 'Whatever goes up comes down. I did.'),
          ('V', 'Before I fell, I was a star. Every night I watched this hill, and the road below it.')]
CAST = {'V': dict(voice='am_liam', speed=.8, fx='dry'), 'E': dict(voice='am_puck', speed=1.0, fx='tin')}
LEVELS = [None, 'light', 'georgia', 'old']
NAME = {None: 'standard (General American)', 'light': 'light Southern', 'georgia': 'Georgia', 'old': 'old Georgia (non-rhotic)'}


def main():
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2)
    out = os.path.join(H, 'southern'); os.makedirs(out, exist_ok=True)
    rec = []
    for lv in LEVELS:
        parts = []
        for who, text in SCRIPT:
            c = CAST[who]; a, ipa = say(text, c['voice'], c['speed'], lv)
            a = V.fx_chain(a, c['fx'])
            heard = ' '.join(s.text for s in m.transcribe(resample_poly(a, 16000, SR).astype(np.float32), language='en', beam_size=5)[0]).strip()
            r = V.recall(text, heard); r = r[0] / max(1, r[1])
            rec.append(dict(level=lv or 'standard', who=who, text=text, ipa=ipa, heard=heard, recall=round(float(r), 3), seconds=round(len(a) / SR, 2)))
            print(rec[-1]['level'], who, rec[-1]['recall'], '|', heard, flush=True)
            parts += [a, np.zeros(int(.55 * SR), np.float32)]
        x = np.concatenate(parts); x = x / (np.abs(x).max() + 1e-9) * .89
        wp = os.path.join(out, f"{lv or 'standard'}.wav")
        with wave.open(wp, 'wb') as w:
            w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
        subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wp, '-af', 'loudnorm=I=-17:TP=-2', '-c:a', 'aac', '-b:a', '160k', '-ar', '48000',
                        wp[:-4] + '.m4a'], check=True)
        os.remove(wp)
    json.dump(dict(rules=__doc__, cast=CAST, speed_factor=.88, lines=rec), open(os.path.join(out, 'southern.json'), 'w'), indent=1, ensure_ascii=False)


if __name__ == '__main__':
    if len(sys.argv) > 1:
        ipa = V.kokoro().tokenizer.phonemize(sys.argv[1], 'en-us')
        for lv in LEVELS: print(f'{lv or "standard":9s}', ipa if lv is None else southern(ipa, lv))
    else:
        main()
