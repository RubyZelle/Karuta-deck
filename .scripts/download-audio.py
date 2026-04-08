import yt_dlp
import json, os, argparse
from datetime import datetime


def time_to_ms(value: int | float | str) -> int:
    try:
        if isinstance(value, (int, float)):
            return int(float(value) * 1000)
        value = str(value).strip()

        # Try full format: HH:MM:SS.mmm
        try:
            t = datetime.strptime(value, "%H:%M:%S.%f")
            return (
                t.hour * 3600 + t.minute * 60 + t.second
            ) * 1000 + t.microsecond // 1000
        except ValueError:
            pass

        # Try HH:MM:SS or MM:SS
        if ":" in value:
            parts = value.split(":")

            if len(parts) == 3:  # HH:MM:SS
                h, m, s = parts
                return int((int(h) * 3600 + int(m) * 60 + float(s)) * 1000)

            elif len(parts) == 2:  # MM:SS
                m, s = parts
                return int((int(m) * 60 + float(s)) * 1000)

        # Fallback: treat as seconds ("18", "18.625")
        return int(float(value) * 1000)

    except Exception as e:
        raise ValueError(f"Invalid time format: {value}") from e


def time_to_s(value: int | float | str) -> float:
    return time_to_ms(value) / 1000.0


def download_and_process_audio(
    url: str, output: str, start: float = 0.0, duration: float = 120.0
) -> str | None:
    os.makedirs(os.path.dirname(output), exist_ok=True)

    ydl_opts: yt_dlp._Params = {  # type: ignore
        "format": "bestaudio/best",
        "outtmpl": os.path.splitext(output)[0] + ".%(ext)s",
        "quiet": True,
        "no_warnings": True,
        "noplaylist": True,
        "download_ranges": lambda info, ydl: [  # type: ignore
            {"start_time": start, "end_time": start + duration}
        ],
        "force_keyframes_at_cuts": True,
        "postprocessors": [
            {
                "key": "FFmpegExtractAudio",
                "preferredcodec": "mp3",
                "preferredquality": "192",
            },
        ],
        "postprocessor_args": {
            "ExtractAudio+ffmpeg": ["-af", "loudnorm=I=-16:LRA=11:TP=-1.5"]
        },
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        try:
            ydl.download([url])  # type: ignore
        except Exception as e:
            print(f"Error processing audio file: {e}")
            return None

    # Move the processed file to the desired output location
    if os.path.exists(output):
        return output
    else:
        print(f"Error: Processed file not found at {output}")
        return None


def valid_directory(path: str) -> str:
    if os.path.isdir(path):
        return path
    else:
        raise argparse.ArgumentTypeError(f"'{path}' is not a valid directory.")


parser = argparse.ArgumentParser(
    description="Download and normalize the audio files for the deck"
)
parser.add_argument(
    "--deck-path",
    type=valid_directory,
    help="Path to the deck directory",
    default=os.path.join(os.path.dirname(__file__), os.path.pardir),
)
parser.add_argument(
    "-f",
    "--force",
    action="store_true",
    help="Force re-download if file already exists",
)
args = parser.parse_args()

path = args.deck_path
if not os.path.isabs(path):
    path = os.path.join(os.path.curdir, path)

with open(os.path.join(path, "deck.json"), "r") as file:
    meta = json.load(file)

print(f"Loaded {meta['name']}\n")

for m in meta["cards"]:
    fout = os.path.join(path, "Sounds", m["audio"])
    if (os.path.isfile(fout) and args.force) or not os.path.isfile(fout):
        if "audio_url" in m and m["audio_url"]:
            print(f"Downloading {m['title']} ({m['anime']} - {m['numbering']})")

            if isinstance(m["audio_url"], str):
                download_and_process_audio(m["audio_url"], fout)
            else:
                download_and_process_audio(
                    m["audio_url"]["url"],
                    fout,
                    time_to_s(m["audio_url"].get("start", 0)),
                    time_to_s(m["audio_url"].get("duration", 120)),
                )

        else:
            print(
                f"ERROR: No download link provided for {m['title']} ({m['anime']} - {m['numbering']})"
            )
