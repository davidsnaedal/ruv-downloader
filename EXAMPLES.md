# RUV Downloader - Examples

## Table of Contents
1. [Single URL Downloads](#single-url-downloads)
2. [Search by Keyword](#search-by-keyword)
3. [Series Downloads](#series-downloads)
4. [Program ID Downloads](#program-id-downloads)
5. [Plex Media Server](#plex-media-server)
6. [Batch Operations](#batch-operations)

---

## Single URL Downloads

### Basic Download (like ruv-dl)
```bash
python ruv_downloader.py -i https://ruv.is/spila/frettir/12345
```

### HD Quality with Subtitles
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -q HD1080 -s
```

### Custom Output Directory
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 -o "D:\Videos\RUV"
```

---

## Search by Keyword

### Search and Download (like ruvsarpur)
```bash
# Refresh schedule first
python ruv_downloader.py --refresh

# Then search and download
python ruv_downloader.py --find "Kastljós" --plex -s
```

### List Matches Without Downloading
```bash
python ruv_downloader.py --find "Útvarp" --list --desc
```

### Download All Episodes of a Show
```bash
python ruv_downloader.py --find "Fréttir" -o "C:\Videos"
```

---

## Series Downloads

### Download All Episodes by Series ID
```bash
# First, find the series ID by listing
python ruv_downloader.py --find "Show Name" --list

# Then download using the SID
python ruv_downloader.py --sid 32145 --plex -s -o "D:\Media\TV Shows"
```

### Multiple Series at Once
```bash
python ruv_downloader.py --sid 32145 12345 67890 --plex -s
```

### Only New Episodes (First Episodes)
```bash
python ruv_downloader.py --sid 32145 --new --list
```

---

## Program ID Downloads

### Specific Episode by PID
```bash
python ruv_downloader.py --pid 123456789 -s
```

### Multiple Specific Episodes
```bash
python ruv_downloader.py --pid 123456 234567 345678 --plex -s
```

---

## Plex Media Server

### Perfect Plex Setup
```bash
python ruv_downloader.py --find "Series Name" \
  --plex \
  -s \
  -o "/path/to/plex/TV Shows" \
  --originaltitle
```

This creates:
```
/path/to/plex/TV Shows/
  Series Name/
    Season 01/
      Series Name - s01e01.mp4
      Series Name - s01e01.is.srt
      Series Name - s01e01.jpg
    poster.jpg
```

### Movies for Plex
```bash
python ruv_downloader.py --find "Movie Name" \
  --plex \
  -s \
  -o "/path/to/plex/Movies"
```

---

## Batch Operations

### Download Entire RÚV Catalog
```bash
# Refresh schedule
python ruv_downloader.py --refresh

# List everything available
python ruv_downloader.py --list | tee available.txt

# Download all (be prepared for LOTS of downloads!)
python ruv_downloader.py --plex -s -o "D:\RUV Archive"
```

### Download Multiple Shows by Keywords
Create `shows.txt`:
```
Kastljós
Fréttir
Útvarp
Silfrið
```

Then run:
```bash
# Windows PowerShell
Get-Content shows.txt | ForEach-Object {
    python ruv_downloader.py --find $_ --plex -s -o "D:\Shows"
}

# Linux/Mac
cat shows.txt | while read show; do
    python ruv_downloader.py --find "$show" --plex -s -o "/media/Shows"
done
```

### Download by Series ID List
Create `series_ids.txt`:
```
32145
12345
67890
```

Then:
```bash
python ruv_downloader.py --sid $(cat series_ids.txt) --plex -s
```

---

## Advanced Examples

### Check What's New
```bash
# Refresh and list only new series
python ruv_downloader.py --refresh --new --list --desc
```

### Download Only Metadata (No Video)
```bash
python ruv_downloader.py --find "Show" --novideo --plex -s
```

### Force Re-download
```bash
python ruv_downloader.py --find "Show" --force -s
```

### Scan Existing Library
```bash
# Mark existing files as already downloaded
python ruv_downloader.py --find "Show" --checklocal
```

### Lower Quality for Faster Downloads
```bash
python ruv_downloader.py --find "Show" -q Normal -o "D:\Low Quality"
```

---

## Scheduled Downloads

### Windows Task Scheduler
Create `download_daily.bat`:
```batch
@echo off
cd C:\Users\YourName\ruv-teest
python ruv_downloader.py --refresh
python ruv_downloader.py --find "Fréttir" --plex -s -o "D:\Shows"
python ruv_downloader.py --find "Kastljós" --plex -s -o "D:\Shows"
```

Schedule this batch file to run daily.

### Linux Cron
```cron
# Download news every day at 9 PM
0 21 * * * cd /home/user/ruv-teest && python ruv_downloader.py --find "Fréttir" --plex -s -o "/media/Shows"
```

---

## Comparison with Original Tools

### ruv-dl Style (Still Works!)
```bash
# Old way (ruv-dl)
python ruv-dl.py -i URL -r 1 -s -f

# New way (same thing)
python ruv_downloader.py -i URL -q HD1080 -s --plex
```

### ruvsarpur Style (Now Working!)
```bash
# Old way (ruvsarpur - broken)
python ruvsarpur.py --find "Show" --plex -q HD1080

# New way (works!)
python ruv_downloader.py --find "Show" --plex -q HD1080 -s
```

---

## Troubleshooting Examples

### Debug Mode
```bash
python ruv_downloader.py --find "Show" --list --debug
```

### Portable Mode (Logs in Current Directory)
```bash
python ruv_downloader.py --find "Show" --plex -s --portable
```

### Keep Partial Downloads on Error
```bash
python ruv_downloader.py -i URL --keeppartial
```

---

## Tips & Tricks

1. **Always refresh before searching**:
   ```bash
   python ruv_downloader.py --refresh && python ruv_downloader.py --find "Show"
   ```

2. **Use `--list` to preview before downloading**:
   ```bash
   python ruv_downloader.py --find "Show" --list
   ```

3. **Combine searches with quality settings**:
   ```bash
   python ruv_downloader.py --find "Show" -q HD720 --plex -s
   ```

4. **Check schedule cache date**:
   ```bash
   # The schedule file shows last refresh date
   cat ~/.ruv_downloader/tvschedule.json | grep date
   ```

5. **Download everything from a category** (after you find the pattern):
   ```bash
   python ruv_downloader.py --find "Drama" --list | grep "SID:" | cut -d: -f1 | xargs python ruv_downloader.py --sid --plex -s
   ```

---

Happy downloading! 🇮🇸


