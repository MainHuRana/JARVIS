import subprocess
import sys
import time
from queue import Empty, SimpleQueue

import numpy as np
from AVFoundation import AVAudioEngine


THRESHOLD = 0.02
MIN_LOUD_SECONDS = 0.12


def _monitor(message=None, timeout=None):

    engine = AVAudioEngine.alloc().init()
    mic = engine.inputNode()

    # Enable macOS voice processing
    ok, error = mic.setVoiceProcessingEnabled_error_(
        True, None
    )

    if not ok:
        raise RuntimeError(
            f"Voice processing failed: {error}"
        )

    fmt = mic.outputFormatForBus_(0)
    rate = fmt.sampleRate()

    if rate <= 0 or fmt.channelCount() == 0:
        raise RuntimeError(
            "Check your Mac's input device and microphone permission."
        )

    audio = SimpleQueue()

    # Microphone callback
    def audio_callback(buffer, when):

        try:
            frames = buffer.frameLength()

            if not frames:
                return

            channels = buffer.floatChannelData()

            if channels is None:
                raise RuntimeError(
                    "Expected Float32 microphone input."
                )

            stride = buffer.stride()

            raw = channels[0].as_buffer(
                frames * stride
            )

            samples = np.frombuffer(
                raw, dtype=np.float32
            )[::stride].copy()

            audio.put(samples)

        except Exception as exc:
            audio.put(exc)

    player = None

    # Install microphone tap
    mic.installTapOnBus_bufferSize_format_block_(
        0,
        1024,
        fmt,
        audio_callback
    )

    try:
        engine.prepare()

        ok, error = engine.startAndReturnError_(None)

        if not ok:
            raise RuntimeError(
                f"Microphone start failed: {error}"
            )

        # Start speaking
        if message is not None:

            player = subprocess.Popen(
                ["/usr/bin/say", " " + message]
            )

        else:
            print(
                f"Listening for up to {timeout:g} seconds. Speak now."
            )

        deadline = (
            time.monotonic() + timeout
            if timeout is not None
            else None
        )

        window = max(1, round(rate * 0.02))
        loud_frames = 0
        received = False

        # Monitor microphone continuously
        while (
            deadline is None
            or time.monotonic() < deadline
        ):

            # Check whether JARVIS finished speaking
            if player is not None:
                if player.poll() is not None:

                    if player.returncode:
                        raise RuntimeError(
                            f"say exited with code {player.returncode}"
                        )

                    return False

            try:
                samples = audio.get(timeout=0.02)

            except Empty:
                continue

            if isinstance(samples, Exception):
                raise samples

            received = True

            # Calculate microphone volume
            for start in range(
                0, len(samples), window
            ):

                part = samples[start:start + window]

                rms = np.sqrt(
                    np.mean(part * part)
                )

                if rms >= THRESHOLD:
                    loud_frames += len(part)

                else:
                    loud_frames = max(
                        0,
                        loud_frames - 2 * len(part)
                    )

                # Detect sustained sound
                if loud_frames >= rate * MIN_LOUD_SECONDS:
                    return True

        if not received:
            raise RuntimeError(
                "No microphone audio arrived. Check microphone access."
            )

        return False

    finally:

        # Stop JARVIS speech
        try:
            if (
                player is not None
                and player.poll() is None
            ):
                player.terminate()

                try:
                    player.wait(timeout=1)

                except subprocess.TimeoutExpired:
                    player.kill()
                    player.wait()

        finally:
            engine.stop()
            mic.removeTapOnBus_(0)


def listen_for_interrupt(timeout=15):

    return _monitor(timeout=timeout)


def speak(message):

    if not message or not message.strip():
        return False

    print("JARVIS:", message)

    return _monitor(message=message)


# Standalone testing
if __name__ == "__main__":

    try:
        if "--demo" in sys.argv:

            stopped = speak(
                "Boss, interrupt me while I am talking. "
                "If you stay quiet, I will finish this sentence."
            )

            print(
                "Interrupted."
                if stopped
                else "Finished speaking."
            )

        else:
            print(
                "Sound detected."
                if listen_for_interrupt()
                else "Timed out."
            )

    except KeyboardInterrupt:
        print("\nStopped.")