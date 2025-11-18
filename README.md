# RUV Downloader v2.0

A powerful Python tool combining **ruv-dl's working API** with **ruvsarpur's advanced search features** to download content from Iceland's RÚV streaming service.

## ✨ What Makes This Special

This project solves a real problem:
- **ruv-dl** works great but only handles direct URLs
- **ruvsarpur** has amazing search/batch features but **broken API** (doesn't work anymore)

**RUV Downloader** gives you the best of both:
- ✅ **Working downloads** (ruv-dl's API method)
- ✅ **Powerful search** (ruvsarpur's features)
- ✅ **Batch operations** (download entire series)
- ✅ **Plex compatibility** (proper organization)

## 🚀 Quick Start

### 1. Install
```bash
cd ruv-teest
pip install -r requirements.txt
```

### 2. Download by URL (like ruv-dl)
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -s
```

### 3. Search and Download (like ruvsarpur)
```bash
# Refresh schedule first
python ruv_downloader.py --refresh

# Search and download
python ruv_downloader.py --find "Kastljós" --plex -s
```

## 📖 Usage Modes

### Mode 1: Direct URL (ruv-dl style)
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 [OPTIONS]
```
- Works exactly like ruv-dl
- No schedule needed
- Instant download

### Mode 2: Keyword Search (ruvsarpur style)
```bash
python ruv_downloader.py --find "keyword" [OPTIONS]
```
- Searches all available RÚV content
- Fuzzy matching
- Download all matching shows

### Mode 3: Series ID
```bash
python ruv_downloader.py --sid 12345 67890 [OPTIONS]
```
- Download entire series by ID
- Multiple series at once
- Perfect for batch downloads

### Mode 4: Program ID  
```bash
python ruv_downloader.py --pid 123456 234567 [OPTIONS]
```
- Specific episodes
- Cherry-pick what you want

## 🎯 Key Features

### From ruv-dl ✅
- **Working API integration**
- Multiple quality levels (HD1080, HD720, Normal)
- HLS stream detection
- Progress bars with ETA
- Subtitle downloads

### From ruvsarpur ✅
- **Keyword search** - Find shows by name
- **Series downloads** - Get entire series
- **Batch operations** - Download multiple shows
- **Schedule caching** - Fast searches
- **Plex formatting** - Perfect media server integration
- **Metadata embedding** - Title, description, etc.
- **Poster downloads** - Artwork for media servers
- **Download tracking** - Remember what you've downloaded

## 📋 Common Examples

### Search for a Show
```bash
# List matches first
python ruv_downloader.py --find "Fréttir" --list

# Then download with Plex format
python ruv_downloader.py --find "Fréttir" --plex -s -o "D:\Media\TV Shows"
```

### Download Entire Series
```bash
# Find the series ID
python ruv_downloader.py --find "Show Name" --list

# Download all episodes
python ruv_downloader.py --sid 32145 --plex -s
```

### Download from URL (Quick & Easy)
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -q HD1080 -s
```

### Batch Download Multiple Series
```bash
python ruv_downloader.py --sid 32145 12345 67890 --plex -s -o "C:\Videos"
```

## 🎛️ Options

### Search/Input (choose one)
- `-i, --input URL` - Direct URL to download
- `--find KEYWORD` - Search by keyword
- `--sid ID [ID ...]` - Download by series ID(s)
- `--pid ID [ID ...]` - Download by program ID(s)

### Schedule & Listing
- `--refresh` - Refresh the TV schedule from RÚV
- `--list` - List matches without downloading
- `--new` - Show only new/first episodes
- `--desc` - Show descriptions when listing

### Quality & Output
- `-q, --quality` - HD1080 (default), HD720, or Normal
- `-o, --output DIR` - Output directory
- `--originaltitle` - Include original title in filename
- `--suffix TEXT` - Add suffix to filenames
- `--plex` - Use Plex-compatible structure

### Download Options
- `-s, --subtitles` - Download subtitles
- `--novideo` - Only download metadata/posters/subs
- `--nometadata` - Skip embedding metadata
- `--force` - Re-download even if recorded
- `--checklocal` - Mark existing files as downloaded
- `--keeppartial` - Keep partial files on error

### System
- `-p, --portable` - Save logs in current directory
- `--ffmpeg PATH` - Path to ffmpeg if not in PATH
- `-d, --debug` - Debug mode
- `-h, --help` - Show help

## 📁 File Organization

### Default Mode
```
Show Name - 2024-01-15 (12345).mp4
```

### Plex Mode (`--plex`)
```
Series Name/
├── Season 01/
│   ├── Series Name - s01e01.mp4
│   ├── Series Name - s01e01.is.srt
│   └── Series Name - s01e01.jpg
└── poster.jpg
```

## 🔄 Workflow Examples

### Daily News Download
```bash
# Setup (once)
python ruv_downloader.py --refresh

# Daily (automated)
python ruv_downloader.py --find "Fréttir" --plex -s -o "D:\News"
```

### Build Complete Series Collection
```bash
# Refresh schedule
python ruv_downloader.py --refresh

# Search for series
python ruv_downloader.py --find "Series" --list

# Download entire series
python ruv_downloader.py --sid 32145 --plex -s -o "D:\Series"
```

### Quick Single Episode
```bash
# Just paste the URL
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -s
```

## 🔧 Setup & Requirements

### Prerequisites
- Python 3.7+
- ffmpeg (must be in PATH)

### Install FFmpeg
**Windows:**
```bash
choco install ffmpeg
```

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

### Install Python Dependencies
```bash
pip install -r requirements.txt
```

## 📖 More Documentation

- **`EXAMPLES.md`** - Comprehensive examples
- **`GETTING_STARTED.md`** - Step-by-step guide
- **`COMPARISON.md`** - Compare with ruv-dl and ruvsarpur
- **`USAGE.md`** - Detailed usage guide

## 🆚 Comparison

| Feature | ruv-dl | ruvsarpur | **RUV Downloader** |
|---------|--------|-----------|-------------------|
| Works Today | ✅ | ❌ Broken | ✅ **Yes** |
| Direct URL | ✅ | ❌ | ✅ **Yes** |
| Keyword Search | ❌ | ✅ | ✅ **Yes** |
| Series Download | ❌ | ✅ | ✅ **Yes** |
| Batch Operations | ❌ | ✅ | ✅ **Yes** |
| Plex Support | ❌ | ✅ | ✅ **Yes** |
| Metadata | Basic | Advanced | ✅ **Advanced** |
| Posters | ❌ | ✅ | ✅ **Yes** |

## 🐛 Troubleshooting

### "Could not locate ffmpeg"
Install ffmpeg or specify location:
```bash
python ruv_downloader.py -i URL --ffmpeg "C:\ffmpeg\bin"
```

### "No matches found"
Refresh the schedule:
```bash
python ruv_downloader.py --refresh
```

### Downloads failing
Check the URL in your browser first, ensure content is playable.

### "Already recorded"
Use `--force` to re-download:
```bash
python ruv_downloader.py --find "Show" --force
```

## 🎯 Pro Tips

1. **Always refresh before searching** (schedule changes daily):
   ```bash
   python ruv_downloader.py --refresh
   ```

2. **Use `--list` to preview** before downloading:
   ```bash
   python ruv_downloader.py --find "Show" --list --desc
   ```

3. **For Plex users**, always use these flags:
   ```bash
   --plex -s --originaltitle
   ```

4. **Schedule cache** is stored in `~/.ruv_downloader/tvschedule.json`

5. **Download history** is in `~/.ruv_downloader/prevrecorded.log`

## 🙏 Credits

- **ruv-dl** - For the working API implementation
- **ruvsarpur** by Sverrir Sigmundarson - For the advanced features
- Combined and enhanced by Dave

## 📄 License

Inherits licenses from parent projects.

## 🎉 What's New in v2.0

- ✅ Full ruvsarpur feature parity
- ✅ Working API (unlike ruvsarpur)
- ✅ Keyword search functionality
- ✅ Series/Program ID downloads
- ✅ Schedule caching
- ✅ Batch operations
- ✅ Better error handling
- ✅ Comprehensive documentation

---

**The best of both worlds - working today!** 🇮🇸

Get started:
```bash
python ruv_downloader.py --refresh
python ruv_downloader.py --find "Your Show" --list
python ruv_downloader.py --find "Your Show" --plex -s
```
