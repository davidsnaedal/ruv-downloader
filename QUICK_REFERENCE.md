# RUV Downloader - Quick Reference Card

## Installation
```bash
pip install -r requirements.txt
# Also install ffmpeg on your system
```

## Three Ways to Use

### 1. Direct URL (Fastest)
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345
```

### 2. Search by Keyword
```bash
python ruv_downloader.py --refresh  # First time only
python ruv_downloader.py --find "Kastljós"
```

### 3. Series/Program ID
```bash
python ruv_downloader.py --sid 12345
python ruv_downloader.py --pid 123456
```

## Essential Commands

| Command | Description |
|---------|-------------|
| `--refresh` | Update RÚV schedule (do this first!) |
| `--list` | Show matches without downloading |
| `--find "keyword"` | Search for shows |
| `--sid 12345` | Download series by ID |
| `--pid 123456` | Download episode by ID |
| `-i URL` | Download from URL |
| `--plex` | Plex-compatible format |
| `-s` | Download subtitles |
| `-o "path"` | Output directory |
| `-q HD1080` | Quality (HD1080/HD720/Normal) |

## Common Workflows

### First Time Setup
```bash
python ruv_downloader.py --refresh
python ruv_downloader.py --find "test" --list
```

### Download for Plex
```bash
python ruv_downloader.py --find "Show Name" --plex -s -o "D:\Media\TV"
```

### Quick Single Download
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -s
```

### List All Available Content
```bash
python ruv_downloader.py --list --desc | less
```

### Download New Episodes Only
```bash
python ruv_downloader.py --find "Series" --new --list
```

## Quality Settings

| Setting | Resolution | Bitrate | Use For |
|---------|-----------|---------|---------|
| `HD1080` | 1920x1080 | 3600kbps | Best quality (default) |
| `HD720` | 1280x720 | 2400kbps | Good quality |
| `Normal` | 852x480 | 1200kbps | Fast downloads |

## File Locations

| What | Where |
|------|-------|
| Downloaded videos | Current directory or `-o` path |
| Download history | `~/.ruv_downloader/prevrecorded.log` |
| Cached schedule | `~/.ruv_downloader/tvschedule.json` |
| Use `--portable` | Saves logs in current directory |

## Troubleshooting

| Problem | Solution |
|---------|----------|
| "ffmpeg not found" | `choco install ffmpeg` (Windows) or `brew install ffmpeg` (Mac) |
| "No matches found" | Run `--refresh` first |
| "Already recorded" | Use `--force` to re-download |
| Slow downloads | Use `-q Normal` for lower quality |

## Examples at a Glance

```bash
# Search and list
python ruv_downloader.py --find "Fréttir" --list

# Download with best settings
python ruv_downloader.py --find "Show" --plex -s -q HD1080

# Multiple series
python ruv_downloader.py --sid 12345 67890 --plex -s

# From URL
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -s

# Everything by keyword
python ruv_downloader.py --find "Iceland" -o "C:\Videos"
```

## Help & Docs

| File | Purpose |
|------|---------|
| `README.md` | Full documentation |
| `EXAMPLES.md` | Many detailed examples |
| `GETTING_STARTED.md` | Beginner guide |
| `COMPARISON.md` | vs ruv-dl and ruvsarpur |
| `python ruv_downloader.py -h` | Built-in help |

## Tips

- Always `--refresh` before first search
- Use `--list` to preview before downloading
- Combine `--plex -s --originaltitle` for perfect Plex setup
- Check `~/.ruv_downloader/prevrecorded.log` to see what you've downloaded
- Use `--checklocal` to mark existing files as downloaded

---

**Need more info?** Check `README.md` or run `python ruv_downloader.py -h`


