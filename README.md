# JARVIS

A voice assistant for macOS built with Python and Ollama. Say **“Hey Jarvis”** to open an app, search the web, manage text files, or ask a follow-up question.

JARVIS routes familiar commands directly to Python functions. For open-ended questions, it sends the conversation history to a local Qwen model and starts speaking as sentences become available.

> **Privacy** · Wake-word detection and language model inference run locally. The current speech recognizer sends command audio to Google's speech recognition service, so voice commands require an internet connection.

## Try it

Say **“Hey Jarvis”** before each command and wait for **“Yes Boss?”**. This example creates a new note, adds a reminder, and displays the result in the terminal.

| Say | What happens |
| --- | --- |
| Create file demo notes dot txt | Creates `~/Documents/demo notes.txt` |
| Append to file demo notes dot txt content Review binary search | Adds “Review binary search” at the end of the file |
| Read file demo notes dot txt | Prints the contents in the terminal |

Choose a fresh filename for the demo. If the file already exists, choose another name before appending.

## Run on macOS

You'll need Python 3, Git, a microphone, and [Ollama for macOS](https://ollama.com/download/mac). The commands below use [Homebrew](https://brew.sh/) for PortAudio, the audio library used by PyAudio.

### 1. Set up the project

```bash
git clone https://github.com/MainHuRana/JARVIS.git
cd JARVIS
python3 -m venv .venv
source .venv/bin/activate
```

If you already have the project, open its directory and activate your existing virtual environment.

### 2. Install the dependencies

```bash
brew install portaudio
python -m pip install --upgrade pip
```

If your checkout includes a `requirements.txt`, install it with `python -m pip install -r requirements.txt`. Otherwise, the core modules use these packages:

```bash
python -m pip install ollama SpeechRecognition PyAudio sounddevice numpy openwakeword ai-edge-litert
```

Download the wake-word models if they aren't already installed.

```bash
python -c "from openwakeword.utils import download_models; download_models()"
```

### 3. Start the model and assistant

Open the Ollama app, then run the following from your project directory.

```bash
ollama pull qwen2.5:3b
python main.py
```

Allow microphone access when prompted. Once the terminal shows `Waiting for wake word...`, say **“Hey Jarvis”**. To quit, wake JARVIS and say **“exit”**, or press **Control+C** in the terminal.

### Optional desktop interface

If your checkout includes `jarvis_face_v2.py`, stop any running copy of `main.py` and launch the face from the same virtual environment.

```bash
python jarvis_face_v2.py
```

Click **Start JARVIS** if the interface opens in preview mode. The face changes expression as JARVIS listens, thinks, and speaks. Run only one launcher at a time to avoid competing for the microphone.

## Voice commands

| Action | Example |
| --- | --- |
| Open an application | “Open Chrome” or “Open VS Code” |
| Search the web | “Search Python list comprehensions” |
| Create a folder | “Create folder practice” |
| Create a file | “Create file notes dot txt” |
| Append text | “Add to file notes dot txt content Practice recursion” |
| Replace text | “Write to file notes dot txt content Practice sorting” |
| Display a file | “Show file notes dot txt” |
| Ask a question | “How does binary search work?” |
| Ask a follow-up | “Can you show me an example in Java?” |

**File handling**

- Paths are relative to `~/Documents`. For example, `Projects/Python/test.py` refers to `~/Documents/Projects/Python/test.py`.
- Say **“dot”** for a file extension. The word **“content”** separates the filename from the text you want to add or write.
- **Write replaces the entire file without confirmation.** Use **append** to preserve existing text. Append adds text exactly at the end, without inserting a space or newline.
- Use disposable files while testing. Speech recognition can mishear filenames, and the workspace path checks are not a complete filesystem sandbox.

## How it works

```mermaid
flowchart TD
    A["Hey Jarvis"] --> B["Capture and transcribe command"]
    B --> C{"Recognized command?"}
    C -->|Yes| D["Run Python action"]
    C -->|No| E["Send question and history to Ollama"]
    E --> F["Stream reply sentence by sentence"]
    D --> G["Speak status or display results"]
    F --> H["Speak with macOS say"]
    G --> A
    H --> A
```

| Module | Responsibility |
| --- | --- |
| `main.py` | Coordinates listening, command execution, and spoken responses |
| `wakeword.py` | Detects “Hey Jarvis” using openWakeWord |
| `command_router.py` | Maps command phrases to actions |
| `action_handler.py` | Handles applications, web searches, and file operations |
| `ai_brain.py` | Streams responses from Ollama and queues sentences for speech |
| `conversation_memory.py` | Stores and retrieves conversation history for follow-up questions |

## Experimental voice interruption

The standalone `voice_interrupt.py` experiment uses Apple's audio engine and NumPy to measure microphone volume. If the file is present, stop JARVIS before running it.

```bash
python -m pip install pyobjc-framework-AVFoundation
python voice_interrupt.py
```

Stay quiet for five seconds, then speak normally. The test reports audio buffers that exceed an RMS volume threshold. Background sounds can trigger it too.

**Still in development** — distinguishing a user's voice from speaker echo, stopping speech mid-sentence, cancelling the rest of the reply, and capturing the next command without another wake word.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Wake word gets no response | Check microphone access for Terminal or VS Code. Run `python -m sounddevice` and compare your input device with the device selected in `wakeword.py`. |
| Wake word works but commands fail | Check internet connectivity and the speech recognition error printed in the terminal. |
| AI questions fail | Open Ollama and run `ollama list` to confirm `qwen2.5:3b` is installed. |
| File cannot be found | Check the path under `~/Documents`. A file in a subfolder needs its relative path. |

---

Built by [Debasis Rana](https://github.com/MainHuRana).
