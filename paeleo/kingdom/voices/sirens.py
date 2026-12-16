"""Sirens: three siren voices made from a written brief, with the series' own engine (Kokoro-82M, Apache-2.0) and
signal processing. No outside voice, sample or model is used.

The briefs (as given; the user's words, after the descriptions on a voice-library page that this session could not open):
  Morwenna  "A low, patient female siren croon, deep and tidal, unhurried and resonant"
  Thessaly  "A honeyed, drifting siren, warm and coaxing, each phrase stretched like a slow ..."
  Vesca     "A breathy, whispered siren lure, close and soft, intimate and murmuring"

Base voices, chosen by measurement (median f0 and periodicity of 15 Kokoro female voices on one line, speed 0.9):
  Morwenna  af_kore    the lowest (148.8 Hz)
  Thessaly  af_bella   the smoothest, most sustained (periodicity 0.81, the highest)
  Vesca     af_nicole  the breathiest (periodicity 0.56, the lowest by far)

Treatments (all here, in numpy/scipy):
  Morwenna  pitch and formants down 2.5 semitones by resampling (Kokoro speed raised to keep the tempo at 0.78);
            a tidal swell (loudness rising and falling over ~8 s); low shelf; a long sea-cave room (2.6 s tail)
  Thessaly  stressed vowels and phrase-final vowels lengthened in the phonemes (IPA length mark; not the lax ɪ ʊ ɛ); speed 0.84; a slow pitch
            drift (+-14 cents at 0.23 Hz) and a faint double, 19 ms behind, drifting the other way; warmth (low shelf,
            gentle saturation, top rolled off above 7 kHz); a medium room
  Vesca     a whisper made from her own voice: the voice's spectral envelope laid on noise (its harmonics smoothed away),
            mixed 60/40 with the voice (breath over tone); close: no room, a little low-end lift, air above 8 kHz

The series' rule for every voice holds: a recogniser must get the words (faster-whisper small.en, recall measured).
Outputs: sirens/{morwenna,thessaly,vesca}.m4a, sirens/sirens.m4a (all three, in turn), sirens/sirens.json.
Usage: python3 sirens.py"""
import os, sys, json, wave, subprocess
import numpy as np
from scipy.signal import resample_poly, lfilter, butter, sosfilt, stft, istft
from scipy.ndimage import gaussian_filter1d
H = os.path.dirname(os.path.abspath(__file__)); K = os.path.dirname(H)
sys.path.insert(0, os.path.join(K, 'titles', 'build', 'series'))
import voice as V
SR = V.SR
OUT = os.path.join(H, 'sirens')
rng = np.random.default_rng(7)

# lines: a proposal. Sirens of the Mechanical River, calling the commuters down; the third is the woman's voice on the
# telephone in Part I ("she knows where it is, and hangs up"). The first line is the same for all three, to compare.
SHARED = 'Come down to the river. Everyone comes down to the river, sooner or later.'
LINES = {
    'morwenna': [SHARED, 'I have been here longer than the road. I was the road, before they paved me.'],
    'thessaly': [SHARED, 'Stay in your lane, sweetheart. Stay in your lane. It goes all the way home.'],
    'vesca':    [SHARED, 'I know where it is. I know where it is.'],
}
BRIEF = {'morwenna': 'A low, patient female siren croon, deep and tidal, unhurried and resonant',
         'thessaly': 'A honeyed, drifting siren, warm and coaxing, each phrase stretched like a slow ...',
         'vesca': 'A breathy, whispered siren lure, close and soft, intimate and murmuring'}


def kokoro(text, voice, speed, ipa=None):
    k = V.kokoro()
    a, sr = (k.create(ipa, voice=voice, speed=speed, lang='en-us', is_phonemes=True) if ipa else
             k.create(text, voice=voice, speed=speed, lang='en-us'))
    return resample_poly(a.astype(np.float64), SR, sr)


def shelf(x, f, gain_db, kind='low'):
    """a first-order shelf: the band below (or above) f raised by gain_db"""
    sos = butter(1, f, kind if kind == 'low' else 'high', fs=SR, output='sos')
    return x + (10 ** (gain_db / 20) - 1) * sosfilt(sos, x)


def room(x, tail, wet, damp):
    """an exponentially decaying noise impulse, darkened over time: tail = seconds to -60 dB"""
    n = int(tail * SR); t = np.arange(n) / SR
    ir = rng.standard_normal(n) * np.exp(-6.9 * t / tail)
    ir = sosfilt(butter(2, damp, 'low', fs=SR, output='sos'), ir); ir[:int(.012 * SR)] *= np.linspace(0, 1, int(.012 * SR))
    from scipy.signal import fftconvolve
    w = np.pad(fftconvolve(x, ir), (0, 1))[:len(x) + n]; w /= np.abs(w).max() + 1e-9
    d = np.concatenate([x, np.zeros(n)])
    return (1 - wet) * d / (np.abs(d).max() + 1e-9) + wet * w


def drift(x, cents, hz, phase=0.0):
    """a slow pitch drift by a time-varying delay (vibrato without changing the length)"""
    t = np.arange(len(x)) / SR
    depth = (2 ** (cents / 1200) - 1) / (2 * np.pi * hz)          # delay swing (s) that gives +-cents
    d = (depth * np.sin(2 * np.pi * hz * t + phase) + depth + .002) * SR
    idx = np.clip(np.arange(len(x)) - d, 0, len(x) - 1)
    return np.interp(idx, np.arange(len(x)), x)


def whisper(x):
    """the voice's spectral envelope laid on noise: harmonics smoothed away across frequency, phase random"""
    f, t, X = stft(x, SR, nperseg=1024, noverlap=768)
    mag = gaussian_filter1d(np.abs(X), sigma=9, axis=0)            # ~200 Hz smoothing: no harmonics left
    ph = np.exp(2j * np.pi * rng.random(X.shape))
    _, w = istft(mag * ph, SR, nperseg=1024, noverlap=768)
    w = w[:len(x)]; w = np.pad(w, (0, len(x) - len(w)))
    return w / (np.abs(w).max() + 1e-9)


def stretch_ipa(ipa):
    """lengthen each stressed vowel, and the last vowel before a phrase ends (the IPA length mark). Not the short lax
    vowels ɪ ʊ ɛ: held long, they turn into other vowels (a stretched 'river' was heard as 'reaver')"""
    vow = 'aeiouæɐɑɒɔəɚɛɜɪʊʌ'; lax = 'ɪʊɛ'
    out = []; stress = False; n = len(ipa)
    for i, c in enumerate(ipa):
        out.append(c)
        if c == 'ˈ': stress = True
        elif c == ' ': stress = False
        elif c in vow and (i + 1 >= n or ipa[i + 1] not in vow + 'ː'):
            rest = ipa[i + 1:].lstrip('ɹlnmŋdtzsk')               # the last vowel of a phrase: only consonants to its end
            if (stress or rest[:1] in ('.', ',', '!', '?', '')) and not (c in lax and (i == 0 or ipa[i - 1] not in vow)):
                out.append('ː')
            stress = False
    return ''.join(out)


def morwenna(text):
    r = 2 ** (2.5 / 12)                                           # resampling by r lowers pitch and formants, slows by r
    a = kokoro(text, 'af_kore', round(.78 * r, 3))
    a = resample_poly(a, int(round(r * 1000)), 1000)
    t = np.arange(len(a)) / SR
    a = a * (1 + .22 * np.sin(2 * np.pi * t / 8.0 - np.pi / 2))     # the tide: rising, then falling, ~8 s
    a = shelf(a, 220, 4.0, 'low')
    return room(a, 2.6, .30, 2600), None


def thessaly(text):
    k = V.kokoro(); ipa = stretch_ipa(k.tokenizer.phonemize(text, 'en-us'))
    a = kokoro(text, 'af_bella', .84, ipa)
    a = .82 * drift(a, 14, .23) + .30 * drift(np.concatenate([np.zeros(int(.019 * SR)), a])[:len(a)], 11, .19, np.pi)
    a = shelf(a, 300, 3.0, 'low')
    a = np.tanh(2.2 * a / (np.abs(a).max() + 1e-9)) / np.tanh(2.2)  # warmth: a little saturation
    a = sosfilt(butter(2, 7000, 'low', fs=SR, output='sos'), a)
    return room(a, 1.4, .20, 4500), ipa


def vesca(text):
    a = kokoro(text, 'af_nicole', .92); a /= np.abs(a).max() + 1e-9
    w = whisper(a)
    env = gaussian_filter1d(np.abs(a), int(.012 * SR))             # the whisper follows the voice's own loudness
    w = w * env / (gaussian_filter1d(np.abs(w), int(.012 * SR)) + 1e-4); w /= np.abs(w).max() + 1e-9
    x = .60 * w + .40 * a
    x = shelf(x, 160, 3.0, 'low'); x = shelf(x, 8000, 3.0, 'high')
    return x, None


MAKE = {'morwenna': morwenna, 'thessaly': thessaly, 'vesca': vesca}


def f0_periodicity(a):
    x = resample_poly(a, 16000, SR); n = 640; f = []; p = []
    for i in range(0, len(x) - n, 160):
        fr = x[i:i + n] * np.hanning(n)
        if np.sqrt((fr ** 2).mean()) < .02 * np.abs(x).max(): continue
        c = np.correlate(fr, fr, 'full')[n - 1:]; c /= c[0] + 1e-9
        j = 40 + np.argmax(c[40:228]); p.append(c[j])
        if c[j] > .45: f.append(16000 / j)
    return round(float(np.median(f)), 1) if f else None, round(float(np.mean(p)), 3)


def write(path, x):
    wp = path + '.wav'; x = x / (np.abs(x).max() + 1e-9) * .89
    with wave.open(wp, 'wb') as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x * 32767).astype('<i2').tobytes())
    subprocess.run(['ffmpeg', '-loglevel', 'error', '-y', '-i', wp, '-af', 'loudnorm=I=-17:TP=-2', '-c:a', 'aac', '-b:a', '160k',
                    '-ar', '48000', path + '.m4a'], check=True)
    os.remove(wp)


def main():
    from faster_whisper import WhisperModel
    m = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=2)
    os.makedirs(OUT, exist_ok=True); rec = []; allp = []
    for name, lines in LINES.items():
        parts = []
        for text in lines:
            x, ipa = MAKE[name](text); x = x / (np.abs(x).max() + 1e-9) * .9
            heard = ' '.join(s.text for s in m.transcribe(resample_poly(x, 16000, SR).astype(np.float32), language='en', beam_size=5)[0]).strip()
            r = V.recall(text, heard); r = r[0] / max(1, r[1]); f0, per = f0_periodicity(x)
            rec.append(dict(siren=name, text=text, heard=heard, recall=round(float(r), 3), f0_hz=f0, periodicity=per,
                            seconds=round(len(x) / SR, 2), **({'ipa': ipa} if ipa else {})))
            print(name, rec[-1]['recall'], f0, per, '|', heard, flush=True)
            parts += [x, np.zeros(int(.8 * SR))]
        y = np.concatenate(parts); write(os.path.join(OUT, name), y); allp += [y, np.zeros(int(.6 * SR))]
    write(os.path.join(OUT, 'sirens'), np.concatenate(allp))
    json.dump(dict(briefs=BRIEF, method=__doc__, lines=rec), open(os.path.join(OUT, 'sirens.json'), 'w'), indent=1, ensure_ascii=False)


if __name__ == '__main__':
    main()
