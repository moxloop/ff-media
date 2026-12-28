# Episode 11 voice test, 28 Dec 2026

Darran, in chat, 28 Dec 2026, 11:48 UK: the three Shorts are approved; the long video is NOT approved. Its content is alright, but the voice is too flat, so he asked for livelier samples of about the first 60 seconds beside the original. No sample is approved.

- `E11_voice_A_original.mp3`: cut from the finished video. 62.9 s.
- `E11_voice_B_livelier.mp3`: same words, livelier delivery. 54.6 s.
- `E11_voice_C_livelier_wording.mp3`: livelier delivery and lightly changed words (`script_C.txt`). 58.4 s.
- All three: film music and effects (moved to the same words in B and C), same 2.6 s sting, same fade, -16 LUFS.

Cause: the long video and the Shorts use the same voice, model and settings (no delivery tags, stability not set), and their raw takes measure alike (long 171 words a minute; Shorts 167, 169 and 179). The Shorts play their takes unbroken. The long video adds 50 s of silence after sentences, taking it to about 145 words a minute.

Voice settings for B and C (Runway, Alistair l30f87tf05uxyknGdDw6, `eleven_v4`, languageCode en, stability 0.5, speed not set), one take each, both opening sections in one call. Tags, in the same places in both:
- `[warm, upbeat]` at the start, `[intrigued]` before "Forty-two" / "But forty-two", `[curious]` before "So how long", `[playful]` before "And so does too long" / "But here's the twist"
- `[bright, friendly]` before "Start with" / "Let's start with", `[energetic]` before "Three planks" / "So three planks"

Measured: median pitch 155 (B) and 157 Hz (C), original takes 144 and 136 Hz. Added pauses 2.9 s and 2.8 s.
Runway tasks: B 96690af6-f684-49d5-8683-1b63cc3937be, C ab79ba04-93cd-42f2-b930-4e382b72f930.

Files: `B.mp3`, `C.mp3` raw takes; `align1.py` word timings; `build.py` makes all three (needs the film build folder from `full-episode/`, with vox.f32, info.json, cues_all.json and the music and effects).
