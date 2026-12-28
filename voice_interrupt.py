from AVFoundation import AVAudioEngine
import time
engine = AVAudioEngine.alloc().init()
input_node = engine.inputNode()
success,error = input_node.setVoiceProcessingEnabled_error_(
    True,None
)
if not success:
    raise RuntimeError(str(error))
print("Audio engine started successfully.")
try:
    time.sleep(5)
finally:
    engine.stop()
print("Audio engine stopped.")
def audio_callback(buffer,when):
    print("Audio received")
    audio_format = input_node.outputFormatForBus(0)
    input_node.installTapOnBus_bufferSize_format_block_(
    0, 1024, audio_format, audio_callback
)
try:
    engine.prepare()
    success,error = engine.startAndReturnError_(None)
    if not success:
        raise RuntimeError(str(error))
    print("Listening:")
    time.sleep(5)
finally:
    engine.stop()
    input_node.removeTapOnBus_(0)
    print('Audio engine stopped')