# What's New in RUV Downloader v2.0

## 🎉 Major Update: Full ruvsarpur Features with Working API!

This version combines **ruv-dl's working API** with **ruvsarpur's powerful features** that were previously broken.

---

## ✨ New Features (from ruvsarpur)

### 1. Keyword Search 🔍
```bash
python ruv_downloader.py --find "Kastljós"
```
- Search all available RÚV content by keyword
- Fuzzy matching for better results
- Search titles, descriptions, and more

### 2. Series Downloads 📺
```bash
python ruv_downloader.py --sid 32145
```
- Download entire series by ID
- Multiple series at once: `--sid 12345 67890`
- Perfect for batch operations

### 3. Program ID Downloads 🎯
```bash
python ruv_downloader.py --pid 123456 234567
```
- Download specific episodes by program ID
- Multiple episodes at once

### 4. Schedule Management 📅
```bash
python ruv_downloader.py --refresh
```
- Download and cache RÚV's entire catalog
- Fast searches without re-downloading
- Auto-updates when needed

### 5. List Mode 📋
```bash
python ruv_downloader.py --find "Show" --list
```
- Preview matches before downloading
- See descriptions with `--desc`
- Check what's available

### 6. New Episodes Filter 🆕
```bash
python ruv_downloader.py --find "Series" --new
```
- Find only first episodes of series
- Great for discovering new content

### 7. Better Batch Operations 🔄
- Download multiple series
- Search and download in one command
- Track downloads automatically

---

## 🔧 What Still Works (from ruv-dl)

### Direct URL Downloads
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345
```
- Same simple URL-based downloads
- No schedule needed
- Instant results

### Quality Selection
```bash
-q HD1080  # Best quality
-q HD720   # Good quality  
-q Normal  # Fastest
```

### All Original Features
- Progress bars with ETA
- Subtitle downloads
- Multiple resolutions
- HLS stream handling

---

## 📊 Comparison

### Before (v1.0 - ruv-dl only)
```bash
# Could only do this:
python ruv_downloader.py -i https://ruv.is/spila/show/12345
```

### After (v2.0 - Full Features)
```bash
# Now you can do all of this:
python ruv_downloader.py -i https://ruv.is/spila/show/12345
python ruv_downloader.py --find "Kastljós"
python ruv_downloader.py --sid 12345 67890
python ruv_downloader.py --pid 123456
python ruv_downloader.py --list
python ruv_downloader.py --refresh
```

---

## 🆚 vs Original Projects

### vs ruvsarpur
| Feature | ruvsarpur | RUV Downloader v2.0 |
|---------|-----------|---------------------|
| Keyword Search | ✅ (but broken) | ✅ **Working!** |
| Series Download | ✅ (but broken) | ✅ **Working!** |
| Schedule Cache | ✅ (but broken) | ✅ **Working!** |
| API | ❌ Broken GraphQL | ✅ **Working REST** |
| IMDB Integration | ✅ | 🔄 Planned |
| Downloads | ❌ Broken | ✅ **Working!** |

### vs ruv-dl
| Feature | ruv-dl | RUV Downloader v2.0 |
|---------|--------|---------------------|
| URL Downloads | ✅ | ✅ **Same!** |
| Keyword Search | ❌ | ✅ **New!** |
| Series Download | ❌ | ✅ **New!** |
| Batch Operations | ❌ | ✅ **New!** |
| Schedule Cache | ❌ | ✅ **New!** |
| List Mode | ❌ | ✅ **New!** |

---

## 🚀 How to Upgrade

### If You Used ruv-dl Before
Your existing command still works:
```bash
# Old
python ruv-dl.py -i URL -r 1 -s

# New (same thing)
python ruv_downloader.py -i URL -q HD1080 -s

# Plus new features!
python ruv_downloader.py --find "Show Name"
```

### If You Used ruvsarpur Before
Good news - it actually works now!
```bash
# Old (broken)
python ruvsarpur.py --find "Show" --plex

# New (working!)
python ruv_downloader.py --find "Show" --plex -s

# First time: refresh the schedule
python ruv_downloader.py --refresh
```

---

## 📖 New Command Reference

### Search Commands (NEW!)
- `--find "keyword"` - Search by keyword
- `--sid ID [ID ...]` - Download by series ID
- `--pid ID [ID ...]` - Download by program ID
- `--refresh` - Update schedule
- `--list` - List without downloading
- `--new` - Show only new episodes
- `--desc` - Show descriptions

### Existing Commands (Still Work!)
- `-i URL` - Download from URL
- `-q QUALITY` - Set quality
- `-s` - Download subtitles
- `--plex` - Plex formatting
- `-o DIR` - Output directory

---

## 🎯 New Workflows

### Workflow 1: Discover and Download
```bash
# 1. Refresh schedule (first time)
python ruv_downloader.py --refresh

# 2. Search for content
python ruv_downloader.py --find "drama" --list

# 3. Download what you want
python ruv_downloader.py --find "Show Name" --plex -s
```

### Workflow 2: Build Series Collection
```bash
# Find series IDs
python ruv_downloader.py --find "Series" --list

# Download entire series
python ruv_downloader.py --sid 12345 67890 --plex -s
```

### Workflow 3: Daily News
```bash
# Set up once
python ruv_downloader.py --refresh

# Run daily (can be automated)
python ruv_downloader.py --find "Fréttir" --plex -s
```

---

## 📚 New Documentation

We've added extensive documentation:

1. **`README.md`** - Complete overview (updated)
2. **`EXAMPLES.md`** - Many real-world examples (NEW!)
3. **`QUICK_REFERENCE.md`** - Cheat sheet (NEW!)
4. **`GETTING_STARTED.md`** - Beginner guide
5. **`COMPARISON.md`** - Feature comparison
6. **`USAGE.md`** - Detailed usage

---

## 🔮 Coming Soon

Features we're planning:
- [ ] IMDB integration (from ruvsarpur)
- [ ] GUI interface
- [ ] Resume partial downloads
- [ ] More search filters
- [ ] Export/import download lists

---

## 💡 Pro Tips for v2.0

1. **Always refresh before first search**:
   ```bash
   python ruv_downloader.py --refresh
   ```

2. **Use list mode to preview**:
   ```bash
   python ruv_downloader.py --find "show" --list --desc
   ```

3. **Combine search with filters**:
   ```bash
   python ruv_downloader.py --find "series" --new --list
   ```

4. **Download multiple series at once**:
   ```bash
   python ruv_downloader.py --sid 12345 67890 11111 --plex -s
   ```

5. **Check your schedule cache**:
   ```bash
   # On Windows
   type %USERPROFILE%\.ruv_downloader\tvschedule.json
   
   # On Mac/Linux
   cat ~/.ruv_downloader/tvschedule.json
   ```

---

## 🐛 Bug Fixes

- Fixed broken GraphQL queries (replaced with working REST API)
- Fixed schedule downloading (now actually works!)
- Improved error handling
- Better progress reporting
- More reliable downloads

---

## 🙏 Thanks

This wouldn't be possible without:
- **ruv-dl** for figuring out the working API
- **ruvsarpur** for showing what's possible
- The community for testing and feedback

---

**Upgrade today and enjoy working search & batch downloads!** 🎉

```bash
# Get started
python ruv_downloader.py --refresh
python ruv_downloader.py --find "your favorite show"
```


