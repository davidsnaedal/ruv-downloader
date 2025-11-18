# Quick Start Guide

## Installation

1. **Install Python 3.7+** if not already installed
2. **Install ffmpeg**:
   - Windows: `choco install ffmpeg` or download from ffmpeg.org
   - macOS: `brew install ffmpeg`
   - Linux: `sudo apt install ffmpeg`

3. **Install Python dependencies**:
```bash
cd ruv-teest
pip install -r requirements.txt
```

## Quick Examples

### 1. Basic Download
```bash
python ruv_downloader.py -i https://ruv.is/spila/frettir/12345
```

### 2. HD Quality with Subtitles
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -r 1 -s
```

### 3. Plex-Compatible (Recommended for Media Servers)
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 --plex -s -d "D:\Media\TV Shows"
```

## Finding RÚV URLs

1. Go to https://ruv.is/sjonvarp
2. Find the show you want
3. Click to start playing
4. Copy the URL from your browser's address bar
5. Use that URL with `-i` parameter

Example URLs:
- `https://ruv.is/spila/frettir/32145`
- `https://ruv.is/spila/dagskra/32145/12345`
- `https://ruv.is/spila/content/32145?ep=12345`

All formats are supported!

## Understanding Options

### Resolution (-r)
- **1** = Best quality (HD1080, 3600kbps) - Default
- **2** = Good quality (HD720, 2400kbps)
- **3** = Normal quality (480p, 1200kbps)

### Output Modes

**Default Mode** (simple filenames):
```
My Show - 2024-01-15 (12345).mp4
```

**Plex Mode** (organized structure):
```
Show Name/
  Season 01/
    Show Name - s01e01.mp4
    Show Name - s01e01.is.srt
  poster.jpg
```

### Subtitles
- `-s` = Download video + subtitles
- `-so` = Download only subtitles (skip video)

## Common Workflows

### Download a Single Episode
```bash
python ruv_downloader.py -i URL
```

### Download to Specific Folder
```bash
python ruv_downloader.py -i URL -d "C:\My Videos"
```

### Re-download Something
```bash
python ruv_downloader.py -i URL --force
```

### Scan Existing Library
If you already have files and want to mark them as downloaded:
```bash
python ruv_downloader.py -i URL --checklocal
```

## File Organization Tips

### For Plex/Jellyfin/Emby
Always use `--plex` mode:
```bash
python ruv_downloader.py -i URL --plex -s -d "/path/to/media"
```

### For Simple Collection
Just use default mode and organize manually:
```bash
python ruv_downloader.py -i URL -d "C:\Videos\Iceland"
```

## Troubleshooting

### "ffmpeg not found"
Make sure ffmpeg is in your PATH, or specify location:
```bash
python ruv_downloader.py -i URL -l "C:\ffmpeg\bin"
```

### "Already recorded"
The script remembers what you've downloaded. Use `--force` to override:
```bash
python ruv_downloader.py -i URL --force
```

### "File already exists"
Either use `--force` to overwrite, or `--checklocal` to just mark it as downloaded.

### Download is slow
This is normal - streaming content takes time. Progress bar shows estimated time remaining.

### Geoblocked content
Some content may only be available in Iceland. Try using a VPN.

## Tips & Tricks

1. **Batch downloads**: Create a text file with URLs (one per line) and loop through them:
   ```bash
   for url in $(cat urls.txt); do python ruv_downloader.py -i "$url" --plex -s; done
   ```

2. **Schedule downloads**: Use Windows Task Scheduler or cron to run downloads automatically

3. **Save disk space**: Use `-r 3` for normal quality if you don't need HD

4. **Backup your history**: The `~/.ruv_downloader/prevrecorded.log` file tracks what you've downloaded

5. **Portable mode**: Use `--portable` to keep logs with your script instead of in your home directory

## Getting Help

View full help:
```bash
python ruv_downloader.py -h
```

Check version:
```bash
python ruv_downloader.py --version
```

---

Happy downloading! 🇮🇸


