#!/usr/bin/env python3
"""Mac only: play randomized near-ultrasonic bursts through the built-in speakers.
On other systems, open index.html in a browser instead.

  python3 mouse_repeller.py --test      5-second check with everyone in the room
  python3 mouse_repeller.py             run for 8 hours (Ctrl+C stops it)
  python3 mouse_repeller.py --hours 6 --volume 60 --low 19500
"""
import argparse, array, json, math, os, random, signal, subprocess, sys, tempfile, time, wave

RATE = 48000          # the built-in speakers' normal rate; nothing above 24 kHz can be played
PEAK = 0.5            # -6 dBFS: headroom so nothing clips into the audible range
FADE = int(RATE * 0.03)  # 30 ms fades: abrupt edges would be heard as clicks


def add_burst(out, low, high):
    """One tone at a time, sweeping between two random pitches."""
    n = int(RATE * random.uniform(0.15, 1.2))
    f0, f1 = random.uniform(low, high), random.uniform(low, high)
    level, phase, step = PEAK * 32767, 0.0, 2 * math.pi / RATE
    for i in range(n):
        phase += step * (f0 + (f1 - f0) * i / n)
        edge = min(i, n - 1 - i)
        gain = 1.0 if edge >= FADE else 0.5 - 0.5 * math.cos(math.pi * edge / FADE)
        out.append(int(level * gain * math.sin(phase)))


def make_wav(path, seconds, low, high):
    out, total = array.array("h"), int(RATE * seconds)
    while len(out) < total:
        for _ in range(random.randint(3, 12)):
            add_burst(out, low, high)
            out.extend([0] * int(RATE * random.uniform(0.05, 0.4)))
        if len(out) < total:
            out.extend([0] * int(RATE * random.uniform(1, 6)))
    del out[total:]  # trim to length, fading the last burst so the cut is silent
    for i in range(FADE):
        out[-1 - i] = int(out[-1 - i] * i / FADE)
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(RATE)
        w.writeframes(out.tobytes())


def osa(script):
    return subprocess.run(["osascript", "-e", script], capture_output=True, text=True, check=True).stdout.strip()


def default_output():
    """Name of the current sound output, and whether it is built into the Mac."""
    raw = subprocess.run(["system_profiler", "-json", "SPAudioDataType"], capture_output=True, text=True).stdout
    for group in json.loads(raw)["SPAudioDataType"]:
        for dev in group.get("_items", []):
            if dev.get("coreaudio_default_audio_output_device") == "spaudio_yes":
                return dev["_name"], dev.get("coreaudio_device_transport") == "coreaudio_device_type_builtin"
    return "unknown", False


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--hours", type=float, default=8)
    p.add_argument("--volume", type=int, default=70, help="0-100")
    p.add_argument("--low", type=int, default=19000, help="lowest pitch in Hz; raise it if anyone hears it")
    p.add_argument("--high", type=int, default=22000, help="highest pitch in Hz")
    p.add_argument("--test", action="store_true", help="play for 5 seconds and exit")
    p.add_argument("--any-output", action="store_true", help="allow monitors and other external speakers")
    a = p.parse_args()
    if not 17000 <= a.low < a.high <= 23000:
        p.error("need 17000 <= --low < --high <= 23000")
    if not 0 <= a.volume <= 100:
        p.error("--volume must be 0-100")

    if sys.platform != "darwin":
        sys.exit("This script only works on a Mac. Open index.html in a browser instead.")
    device, built_in = default_output()
    print(f"Sound output: {device}")
    if not built_in and not a.any_output:
        sys.exit("That is not the Mac's own speaker. Switch the output in System Settings > Sound, "
                 "or add --any-output to use it anyway.")

    # Closing the terminal or killing the process must also restore the volume.
    for s in (signal.SIGTERM, signal.SIGHUP):
        signal.signal(s, lambda *_: sys.exit(0))

    old_volume = osa("output volume of (get volume settings)")
    old_muted = osa("output muted of (get volume settings)")
    seconds = 5 if a.test else a.hours * 3600
    player = None
    with tempfile.TemporaryDirectory() as tmp:
        wav = os.path.join(tmp, "bursts.wav")
        try:
            print("Generating sound (up to 15 seconds)...", flush=True)
            make_wav(wav, min(seconds, 600), a.low, a.high)
            osa(f"set volume output volume {a.volume} without output muted")
            end = time.monotonic() + seconds
            print(f"Playing {a.low}-{a.high} Hz at volume {a.volume} until "
                  f"{time.strftime('%H:%M:%S', time.localtime(time.time() + seconds))}. Ctrl+C to stop.", flush=True)
            while (left := end - time.monotonic()) > 0:
                # caffeinate -i keeps the Mac awake; the screen can still switch off
                player = subprocess.Popen(["caffeinate", "-i", "afplay", wav])
                try:
                    if player.wait(timeout=None if a.test else left) != 0:
                        sys.exit("Playback failed.")
                    if a.test:
                        break
                except subprocess.TimeoutExpired:
                    break
        except KeyboardInterrupt:
            pass
        finally:
            if player and player.poll() is None:
                osa("set volume output volume 0")  # silence first, so stopping doesn't click
                time.sleep(0.2)
                player.terminate()
            osa(f"set volume output volume {old_volume}")
            osa(f"set volume output muted {old_muted}")
            print(f"\nStopped. Volume is back to {old_volume}.")


if __name__ == "__main__":
    main()
