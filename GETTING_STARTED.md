# Getting Started with RUV Downloader

## 🚀 Quick Start (5 Minutes)

### Step 1: Install FFmpeg

**Windows (with Chocolatey):**
```bash
choco install ffmpeg
```

**Or download manually:** https://ffmpeg.org/download.html

**macOS:**
```bash
brew install ffmpeg
```

**Linux:**
```bash
sudo apt install ffmpeg
```

### Step 2: Install Python Dependencies

```bash
cd C:\Users\dave\git\ruv-teest
pip install -r requirements.txt
```

### Step 3: Test Installation

```bash
python test_download.py
```

This will check if everything is installed correctly.

### Step 4: Download Your First Video

```bash
python ruv_downloader.py -i https://ruv.is/spila/YOUR-SHOW-URL
```

**That's it!** 🎉

---

## 📺 Finding Content to Download

1. Go to **https://ruv.is/sjonvarp**
2. Browse or search for content
3. Click on what you want to watch
4. **Copy the URL** from your browser
5. Use that URL with the downloader

### Example URLs:
```
https://ruv.is/spila/frettir/32145
https://ruv.is/spila/kastljosid/32145/12345
https://ruv.is/spila/movie-name/12345?ep=67890
```

All formats work! ✅

---

## 🎯 Common Use Cases

### 1. Download for Watching Later
```bash
python ruv_downloader.py -i YOUR_URL
```

File saved as: `Show Name - 2024-01-15 (12345).mp4`

### 2. Download with Subtitles
```bash
python ruv_downloader.py -i YOUR_URL -s
```

Gets both video and `.srt` subtitle files.

### 3. For Plex Media Server
```bash
python ruv_downloader.py -i YOUR_URL --plex -s -d "D:\Media\TV Shows"
```

Creates proper folder structure:
```
D:\Media\TV Shows\
  Show Name\
    Season 01\
      Show Name - s01e01.mp4
      Show Name - s01e01.is.srt
      Show Name - s01e01.jpg
    poster.jpg
```

### 4. Download Lower Quality (Faster)
```bash
python ruv_downloader.py -i YOUR_URL -r 3
```

Quality options:
- `-r 1` = HD1080 (best quality, default)
- `-r 2` = HD720 (good quality)
- `-r 3` = Normal (fastest download)

### 5. Download Multiple Shows

Create `urls.txt`:
```
https://ruv.is/spila/show1/12345
https://ruv.is/spila/show2/67890
https://ruv.is/spila/show3/11111
```

Then run:
```bash
# Windows PowerShell
Get-Content urls.txt | ForEach-Object { python ruv_downloader.py -i $_ --plex -s }

# Linux/Mac
cat urls.txt | xargs -I {} python ruv_downloader.py -i {} --plex -s
```

---

## 🔧 Configuration Options

### Where Files Are Saved

**Default:** Current directory
**Custom:** Use `-d` or `--output-dir`

```bash
python ruv_downloader.py -i URL -d "C:\My Videos\Iceland"
```

### Custom Filename

```bash
python ruv_downloader.py -i URL -o "My Custom Name"
```

### Download History

The script remembers what you've downloaded in:
- **Windows:** `C:\Users\YourName\.ruv_downloader\prevrecorded.log`
- **Mac/Linux:** `~/.ruv_downloader/prevrecorded.log`

To keep logs portable (in current folder):
```bash
python ruv_downloader.py -i URL --portable
```

---

## 🐛 Troubleshooting

### "Could not locate ffmpeg"
**Solution:**
1. Install ffmpeg (see Step 1 above)
2. OR specify location: `python ruv_downloader.py -i URL -l "C:\ffmpeg\bin"`

### "Program ID not found"
**Possible causes:**
- URL is incorrect
- Content has been removed from RÚV
- Network connection issue

**Try:**
1. Check URL in browser first
2. Make sure content is playing on ruv.is
3. Copy URL exactly as shown in browser

### "Already recorded"
The script remembers downloads to avoid duplicates.

**Options:**
- Use `--force` to re-download anyway
- Delete the log file to reset history

### "Module not found"
You're missing dependencies.

**Fix:**
```bash
pip install -r requirements.txt
```

If still issues:
```bash
pip install requests colorama termcolor fuzzywuzzy python-levenshtein python-dateutil
```

### "403 Forbidden"
Content might be geoblocked.

**Options:**
- Use VPN (if outside Iceland)
- Content might not be available for download

---

## 📚 More Information

- **Full documentation:** See `README.md`
- **Detailed usage:** See `USAGE.md`
- **Comparison with other tools:** See `COMPARISON.md`
- **Get help:** Run `python ruv_downloader.py -h`

---

## 💡 Pro Tips

1. **Batch download at night:** Use Task Scheduler (Windows) or cron (Linux/Mac)

2. **Save bandwidth:** Use `-r 2` or `-r 3` for lower quality

3. **Organize automatically:** Always use `--plex` mode if you have a media server

4. **Keep subtitles:** Always add `-s` to get subtitles

5. **Check before downloading:** Use `--checklocal` to scan existing files

6. **Backup your history:** Save `~/.ruv_downloader/prevrecorded.log`

---

## 🎬 Example Session

```bash
# Check if setup is correct
python test_download.py

# Download a show in best quality with subtitles
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -s

# Download another show to specific folder
python ruv_downloader.py -i https://ruv.is/spila/movie/67890 -d "D:\Videos" --plex

# Download only subtitles for something
python ruv_downloader.py -i https://ruv.is/spila/show/11111 -so
```

---

## ✅ Next Steps

1. ✅ Installed everything
2. ✅ Downloaded your first video
3. 📖 Read `USAGE.md` for more examples
4. 🎯 Set up your preferred download folder
5. 🎬 Start building your collection!

---

**Need help?** Check the other documentation files or the help command:
```bash
python ruv_downloader.py -h
```

**Happy downloading!** 🇮🇸✨


