#!/usr/bin/env python
# coding=utf-8
"""
Quick test script to verify RUV Downloader is working
Replace the URL with an actual RÚV URL to test
"""

import subprocess
import sys

# Test URLs (replace with real ones)
TEST_URLS = [
    # Add real RÚV URLs here, format:
    # "https://ruv.is/spila/some-show/12345",
]

def test_basic_download(url):
    """Test basic download functionality"""
    print(f"\n{'='*60}")
    print(f"Testing basic download: {url}")
    print('='*60)
    
    cmd = [
        sys.executable,
        "ruv_downloader.py",
        "-i", url,
        "-r", "3",  # Use lowest quality for testing
        "--checklocal"  # Don't actually download if exists
    ]
    
    result = subprocess.run(cmd, capture_output=True, text=True)
    print(result.stdout)
    
    if result.returncode == 0:
        print("✅ Test passed!")
        return True
    else:
        print("❌ Test failed!")
        print(result.stderr)
        return False

def test_help():
    """Test that help works"""
    print(f"\n{'='*60}")
    print("Testing help command")
    print('='*60)
    
    cmd = [sys.executable, "ruv_downloader.py", "-h"]
    result = subprocess.run(cmd, capture_output=True, text=True)
    
    if "RUV Downloader" in result.stdout or "Required arguments" in result.stdout:
        print("✅ Help command works!")
        return True
    else:
        print("❌ Help command failed!")
        return False

def test_imports():
    """Test that all required modules can be imported"""
    print(f"\n{'='*60}")
    print("Testing Python imports")
    print('='*60)
    
    modules = [
        "requests",
        "colorama",
        "termcolor",
        "fuzzywuzzy",
        "dateutil"
    ]
    
    all_ok = True
    for module in modules:
        try:
            __import__(module)
            print(f"✅ {module}")
        except ImportError:
            print(f"❌ {module} - NOT FOUND")
            all_ok = False
    
    return all_ok

def test_ffmpeg():
    """Test that ffmpeg is available"""
    print(f"\n{'='*60}")
    print("Testing ffmpeg/ffprobe")
    print('='*60)
    
    import shutil
    
    ffmpeg = shutil.which("ffmpeg")
    ffprobe = shutil.which("ffprobe")
    
    if ffmpeg:
        print(f"✅ ffmpeg found: {ffmpeg}")
    else:
        print("❌ ffmpeg NOT FOUND")
    
    if ffprobe:
        print(f"✅ ffprobe found: {ffprobe}")
    else:
        print("❌ ffprobe NOT FOUND")
    
    return ffmpeg is not None and ffprobe is not None

def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("RUV DOWNLOADER TEST SUITE")
    print("="*60)
    
    results = {
        "Imports": test_imports(),
        "FFmpeg": test_ffmpeg(),
        "Help Command": test_help(),
    }
    
    # Only test downloads if we have URLs
    if TEST_URLS:
        for i, url in enumerate(TEST_URLS, 1):
            results[f"Download Test {i}"] = test_basic_download(url)
    else:
        print("\n" + "="*60)
        print("⚠️  No test URLs configured")
        print("Add real RÚV URLs to TEST_URLS list in this script")
        print("="*60)
    
    # Summary
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, passed in results.items():
        status = "✅ PASS" if passed else "❌ FAIL"
        print(f"{test_name}: {status}")
    
    all_passed = all(results.values())
    
    print("\n" + "="*60)
    if all_passed:
        print("🎉 ALL TESTS PASSED!")
    else:
        print("⚠️  SOME TESTS FAILED")
        print("\nTo fix:")
        print("1. Install missing modules: pip install -r requirements.txt")
        print("2. Install ffmpeg: https://ffmpeg.org/download.html")
        print("3. Add valid test URLs to TEST_URLS in this script")
    print("="*60 + "\n")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())


