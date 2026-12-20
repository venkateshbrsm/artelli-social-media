#!/usr/bin/env python3
"""Audit an actual Reel and cover. Requires Python 3, Pillow, FFmpeg and ffprobe.
Strict release mode also requires a reviewed production manifest and recent covers.
An audit alone is not authorization to publish.
"""
import argparse
import array
import hashlib
import json
import math
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageOps, ImageDraw

def run(*args):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE).stdout

def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()

def db(value):
    return round(20 * math.log10(max(value, 1e-12)), 2)

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("video")
    p.add_argument("cover")
    p.add_argument("--recent-cover", action="append", default=[])
    p.add_argument("--manifest", help="Reviewed manifest JSON (required for release)")
    p.add_argument("--audit", action="store_true", help="Technical audit, never release approval")
    p.add_argument("--output", required=True)
    p.add_argument("--sheet", help="Contact sheet sampling the whole video at 1-second intervals")
    a = p.parse_args()
    errors, warnings = [], []
    result = {"video": str(a.video), "cover": str(a.cover), "errors": errors,
              "warnings": warnings, "video_sha256": sha(a.video), "cover_sha256": sha(a.cover)}
    info = json.loads(run("ffprobe", "-v", "error", "-show_streams", "-show_format",
                          "-of", "json", a.video))
    streams = info["streams"]
    vs = next((s for s in streams if s["codec_type"] == "video"), {})
    aus = next((s for s in streams if s["codec_type"] == "audio"), {})
    duration = float(info["format"]["duration"])
    w, h = vs.get("width", 0), vs.get("height", 0)
    result.update(duration=duration, width=w, height=h, video_codec=vs.get("codec_name"),
                  audio_codec=aus.get("codec_name"))
    if not (w >= 720 and h >= 1280 and abs(w/h - 9/16) < .005):
        errors.append("Video must be vertical 9:16, minimum 720x1280.")
    if vs.get("codec_name") != "h264":
        errors.append("Expected H.264 video.")
    if aus.get("codec_name") != "aac":
        errors.append("Expected AAC music track.")
    try:
        run("ffmpeg", "-v", "error", "-xerror", "-i", a.video,
            "-map", "0:v:0", "-map", "0:a:0", "-f", "null", "-")
        result["full_decode"] = "pass"
    except subprocess.CalledProcessError:
        result["full_decode"] = "fail"
        errors.append("Full audiovisual decode failed.")
    if aus:
        pcm = array.array("h")
        pcm.frombytes(run("ffmpeg", "-v", "error", "-i", a.video, "-map", "0:a:0",
                          "-ac", "1", "-ar", "16000", "-f", "s16le", "-"))
        if sys.byteorder != "little":
            pcm.byteswap()
        peak = db(max(map(abs, pcm), default=0)/32768)
        rms = db(math.sqrt(sum(x*x for x in pcm)/max(1,len(pcm)))/32768)
        silent, longest, current = 0, 0, 0
        windows = 0
        for i in range(0, len(pcm), 8000):
            win = pcm[i:i+8000]
            if len(win) < 4000:
                continue
            windows += 1
            quiet = db(math.sqrt(sum(x*x for x in win)/len(win))/32768) < -50
            silent += int(quiet)
            current = current + 1 if quiet else 0
            longest = max(current, longest)
        result["audio"] = {"peak_dbfs_mono": peak, "rms_dbfs_mono": rms,
            "silent_window_fraction": round(silent/max(1,windows),3),
            "longest_near_silent_seconds": longest*.5, "decoded_seconds": len(pcm)/16000}
        if peak >= -.1: errors.append("Music peaks at or near clipping.")
        if rms < -42: errors.append("Music is missing or excessively quiet.")
        if longest >= 3: errors.append("At least 3 seconds of effectively silent audio.")
        if abs(len(pcm)/16000-duration)> .5: errors.append("Audio and video duration mismatch.")
    with Image.open(a.cover) as im:
        cw, ch = im.size
        im.verify()
    result["cover_dimensions"] = [cw,ch]
    if cw < 720 or ch < 1280 or abs(cw/ch-9/16) > .005:
        errors.append("Cover must be minimum 720x1280 and 9:16.")
    result["recent_cover_hashes"] = {x: sha(x) for x in a.recent_cover}
    if result["cover_sha256"] in result["recent_cover_hashes"].values():
        errors.append("Cover is byte-identical to a recent published cover.")
    # Frame differences are a technical signal, not evidence of meaningful visual variation.
    raw = run("ffmpeg","-v","error","-i",a.video,"-vf","fps=1,scale=144:256",
              "-pix_fmt","rgb24","-f","rawvideo","-")
    size = 144*256*3
    frames = [Image.frombytes("RGB",(144,256),raw[i:i+size])
              for i in range(0,len(raw)-size+1,size)]
    from PIL import ImageChops, ImageStat
    diffs = [round(sum(ImageStat.Stat(ImageChops.difference(x,y)).mean)/3,2)
             for x,y in zip(frames, frames[1:])]
    result["frame_samples"] = len(frames)
    result["one_second_frame_mean_rgb_delta"] = diffs
    if diffs and sum(d < 1 for d in diffs) / len(diffs) > .45:
        warnings.append("Many near-static seconds; inspect actual visual beats and readability.")
    if a.sheet and frames:
        cols = 7
        sheet = Image.new("RGB", (cols*154, math.ceil(len(frames)/cols)*280), "#fff")
        draw = ImageDraw.Draw(sheet)
        for i, frame in enumerate(frames):
            x,y = (i%cols)*154, (i//cols)*280
            sheet.paste(frame,(x+5,y+3))
            draw.text((x+5,y+261), f"{i:02d}s", fill="#222")
        sheet.save(a.sheet,quality=90)
    if not a.audit:
        if not a.manifest:
            errors.append("A reviewed production manifest is required.")
        if len(a.recent_cover) < 7:
            errors.append("Provide covers for all seven most recent published Reels.")
        if a.manifest:
            m = json.loads(Path(a.manifest).read_text())
            for key in ("topic", "palette", "layout", "asset_sources", "music_source",
                        "caption", "review_evidence"):
                if not m.get(key): errors.append(f"Missing manifest field: {key}")
            for key in ("fresh_palette", "distinct_layout", "fresh_visual_assets",
                        "music_variety", "readability", "factual_accuracy",
                        "meaningful_visual_changes", "cover_reviewed",
                        "closing_contacts_reviewed", "audio_audited",
                        "ai_disclosure_checked"):
                if m.get("review",{}).get(key) is not True:
                    errors.append(f"Review not passed: {key}")
            if m.get("video_sha256") != result["video_sha256"] or m.get("cover_sha256") != result["cover_sha256"]:
                errors.append("Review manifest must be tied to these exact media bytes.")
            beats = m.get("visual_beats_seconds",[])
            end = m.get("closing_start_seconds", duration)
            if not isinstance(end,(int,float)) or duration-end < 4.9 or end < 0:
                errors.append("Hold branded closing screen at least 5 seconds.")
            if (not beats or beats[0] != 0 or beats != sorted(set(beats)) or
                any(t < 0 or t > end for t in beats)):
                errors.append("List meaningful visual beat timestamps from zero through closing start.")
            elif any(b-a>5.5 for a,b in zip(beats,beats[1:]+[end])):
                errors.append("More than 5.5 seconds without a meaningful visual beat before closing.")
            for contact in ("artellidigital.com","info@artellidigital.com","7760111184"):
                if contact not in m.get("caption",""):
                    errors.append(f"Caption missing {contact}.")
    result["status"] = "FAIL" if errors else ("AUDIT_PASS_NOT_RELEASE_APPROVAL" if a.audit else "PASS")
    Path(a.output).write_text(json.dumps(result,indent=2)+"\n")
    print(result["status"], "; ".join(errors or warnings))
    return int(bool(errors))

if __name__ == "__main__":
    sys.exit(main())
