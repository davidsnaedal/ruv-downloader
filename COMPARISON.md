# Project Comparison: ruv-dl vs ruvsarpur vs RUV Downloader

## Why This Combined Project Exists

### The Problem
- **ruv-dl**: Works great but lacks advanced features
- **ruvsarpur**: Has amazing features but broken web lookups (outdated API)

### The Solution
**RUV Downloader** combines the best of both:
- ✅ Working API from ruv-dl
- ✅ Advanced features from ruvsarpur

---

## Feature Comparison

| Feature | ruv-dl | ruvsarpur | **RUV Downloader** |
|---------|--------|-----------|-------------------|
| **Working API** | ✅ Yes | ❌ No | ✅ **Yes** |
| **Plex Support** | ❌ No | ✅ Yes | ✅ **Yes** |
| **Metadata Embedding** | ❌ Basic | ✅ Advanced | ✅ **Advanced** |
| **Poster Downloads** | ❌ No | ✅ Yes | ✅ **Yes** |
| **IMDB Integration** | ❌ No | ✅ Yes | 🔄 **Planned** |
| **Subtitle Downloads** | ✅ Basic | ✅ Advanced | ✅ **Advanced** |
| **Progress Tracking** | ❌ No | ✅ Yes | ✅ **Yes** |
| **Multi-Episode Support** | ✅ Basic | ✅ Advanced | ✅ **Advanced** |
| **Quality Selection** | ✅ Yes | ✅ Yes | ✅ **Yes** |
| **File Organization** | ❌ Basic | ✅ Advanced | ✅ **Advanced** |

---

## Technical Differences

### API Endpoints

**ruv-dl** (Working):
```python
https://api.ruv.is/api/programs/program/{content_ids}
```

**ruvsarpur** (Broken):
```python
https://www.ruv.is/gql/...  # GraphQL endpoints
https://api.ruv.is/api/programs/featured/tv  # Outdated
```

**RUV Downloader** (Working):
```python
# Uses ruv-dl's working API approach
https://api.ruv.is/api/programs/program/{content_ids}
```

### Code Structure

**ruv-dl**:
- Simple, focused
- Single purpose
- Easy to understand
- ~450 lines of code

**ruvsarpur**:
- Feature-rich
- Complex
- Many dependencies
- ~1660 lines of code

**RUV Downloader**:
- Best of both
- Modular design
- Clean separation
- ~600 lines of code

---

## What Was Taken From Each Project

### From ruv-dl
```python
✅ API endpoint structure
✅ URL parsing logic
✅ HLS stream detection
✅ ffmpeg integration
✅ Progress bar implementation
✅ Quality selection logic
```

### From ruvsarpur
```python
✅ Plex folder structure
✅ Metadata embedding
✅ Poster/artwork downloads
✅ Subtitle conversion
✅ Download tracking
✅ File naming conventions
✅ Configuration management
```

---

## Migration Guide

### From ruv-dl

If you were using:
```bash
python ruv-dl.py -i URL -r 1 -s -f
```

Now use:
```bash
python ruv_downloader.py -i URL -r 1 -s --plex
```

The syntax is almost identical!

### From ruvsarpur

If you were using:
```bash
python ruvsarpur.py --sid 12345 --plex -q HD1080
```

Now use:
```bash
python ruv_downloader.py -i https://ruv.is/spila/show/12345 --plex -r 1
```

Note: Direct URL input instead of series ID. This is actually more convenient!

---

## Performance Comparison

| Metric | ruv-dl | ruvsarpur | RUV Downloader |
|--------|--------|-----------|----------------|
| Startup Time | Fast | Slow | Fast |
| API Calls | Minimal | Many | Minimal |
| Memory Usage | Low | Medium | Low |
| Reliability | ⭐⭐⭐⭐⭐ | ⭐⭐ (broken) | ⭐⭐⭐⭐⭐ |

---

## Why Not Just Fix ruvsarpur?

1. **API overhaul needed**: The entire API layer would need rewriting
2. **Too complex**: 1600+ lines with GraphQL, scheduling, IMDB lookups
3. **Maintenance burden**: Keeping all features while fixing core
4. **Fresh start better**: Clean code, modern practices

Instead, we:
- Started with working code (ruv-dl)
- Added features incrementally
- Kept it simple and maintainable

---

## Future Roadmap

### Phase 1 (Current) ✅
- Working downloads
- Plex support
- Subtitles
- Metadata
- Posters

### Phase 2 (Next) 🔄
- [ ] IMDB integration
- [ ] Series detection
- [ ] Batch downloads
- [ ] Search functionality

### Phase 3 (Future) 📋
- [ ] GUI interface
- [ ] Scheduling
- [ ] Resume downloads
- [ ] Format conversion

---

## Which Should You Use?

### Use **RUV Downloader** if:
- ✅ You want something that works TODAY
- ✅ You use Plex/Jellyfin/Emby
- ✅ You want good organization
- ✅ You want active maintenance

### Use **ruv-dl** if:
- You only need basic downloads
- You prefer minimal dependencies
- You don't need Plex support

### Use **ruvsarpur** if:
- You can fix the API yourself
- You need the advanced IMDB features TODAY
- You're okay with broken downloads

---

## Credits

This project would not exist without:

- **ruv-dl** for solving the API puzzle
- **ruvsarpur** (Sverrir Sigmundarson) for showing what's possible
- The Python community for excellent libraries
- RÚV for providing the content

---

## Contributing

Want to help? The project is designed to be maintainable:

1. `ruv_downloader.py` - Main logic
2. `utilities.py` - Helper functions  
3. `arguments.py` - CLI interface

Each component is independent and testable.

---

**Built with ❤️ combining the best of both worlds**


