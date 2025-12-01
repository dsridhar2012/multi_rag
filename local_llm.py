"""
A thin wrapper around llama.cpp's main binary. Produces completion for a prompt.
Requires llama.cpp binary compiled and accessible (SETTINGS['LLAMA_CPP_BIN']).
"""
import subprocess
import shlex
from settings import SETTINGS


def generate(prompt: str, max_tokens: int = 512, temp: float = 0.0):
    cmd = [
        SETTINGS['LLAMA_CPP_BIN'],
        "-m", SETTINGS['MODEL_PATH'],
        "-p", prompt,
        "-n", str(max_tokens),
        "-t", "4",
        "--temp", str(temp),
        "--color", "false"
    ]
    try:
        out = subprocess.check_output(cmd, stderr=subprocess.STDOUT, text=True)
    except subprocess.CalledProcessError as e:
        out = e.output
    return out


if __name__ == '__main__':
    print(generate('Hello. Give 1-sentence summary about fever.'))
