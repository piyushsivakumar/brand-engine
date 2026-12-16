"""Free voiceover with Kokoro ONNX. Model files are downloaded, not committed (see README).

Model paths come from KOKORO_MODEL / KOKORO_VOICES, else engine/models/.
Usage: python3 engine/tts.py "Text to say" out.wav [voice]
"""
import os, sys
import soundfile as sf
from kokoro_onnx import Kokoro

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from brand import BRAND

MODEL = os.environ.get('KOKORO_MODEL', os.path.join(HERE, 'models', 'kokoro-v1.0.int8.onnx'))
VOICES = os.environ.get('KOKORO_VOICES', os.path.join(HERE, 'models', 'voices-v1.0.bin'))
V = BRAND['voice']
k = Kokoro(MODEL, VOICES)


def say(text, out, voice=None, speed=None):
    s, sr = k.create(text, voice=voice or V['default_voice'], speed=speed or V['speed'], lang=V['lang'])
    sf.write(out, s, sr)
    return len(s) / sr


if __name__ == '__main__':
    print(say(sys.argv[1], sys.argv[2], *(sys.argv[3:4] or [])))
