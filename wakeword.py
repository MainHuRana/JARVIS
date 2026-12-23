
import sys
import types

import sounddevice as sd
import numpy as np

# LiteRT compatibility bridge for OpenWakeWord
import ai_edge_litert.interpreter as tflite

tflite_runtime = types.ModuleType("tflite_runtime")
tflite_runtime.interpreter = tflite

sys.modules["tflite_runtime"] = tflite_runtime
sys.modules["tflite_runtime.interpreter"] = tflite

from openwakeword.model import Model


def wait_for_wake_word():

    # Load the Hey Jarvis wake-word model
    model = Model(
        wakeword_models=["hey_jarvis"]
    )

    print("JARVIS: Waiting for wake word...")

    # Keep microphone open continuously
    with sd.InputStream(
        samplerate=16000,
        channels=1,
        dtype="int16",
        device=1,
        blocksize=1280
    ) as stream:

        while True:

            audio, overflowed = stream.read(1280)

            audio = np.squeeze(audio)

            # Send audio to wake-word model
            prediction = model.predict(audio)

            score = prediction["hey_jarvis"]

            if overflowed:
                print("WARNING: Audio buffer overflow!")

            # Activate JARVIS when wake word is detected
            if score > 0.5:

                print("JARVIS: Wake word detected!")

                return


if __name__ == "__main__":
    wait_for_wake_word()
