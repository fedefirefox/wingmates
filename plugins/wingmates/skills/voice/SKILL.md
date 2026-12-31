---
name: voice
description: "Prepare original voice cues, speech timing, facial animation and in-game audio tests for Unreal."
---

# Make speech feel alive

1. Record permissions for the chosen voice, model and output. Use an original voice. Keep text, pronunciation, emotion, take ID, start and end. Pre-render repeated short cues. The project used offline Kokoro, phonetic input and 48 kHz WAV exports for several casting intensities.
2. Check clipping, leading silence and duration. Preserve consonants when trimming. Import, bind to the event, cook and log the playing sound. Verify quiet speech and shouts over action without playing a cue twice.
3. Drive lips from timed phonemes where available. A text fallback blends closed M/B/P, rounded O/U/W, wide E/I and open A against playback progress. Hold mood and gaze between sounds. Move beard, brows and lashes with the face.
4. Watch profile and front for teeth penetration, drift and cutoff. Interrupt and replay. Test packaged audio with an active device. A benchmark flag muted one recording path.
