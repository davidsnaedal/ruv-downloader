#!/usr/bin/env python
# coding=utf-8
"""
Utility functions for RUV Downloader
Combined from ruv-dl and ruvsarpur projects
"""

import os
import sys
import re
import requests
from termcolor import colored

# Color configuration
clr = {
    1: '\033[90m',        # Grey
    2: '\033[4;90m',      # Grey underline
    3: '\033[1;93;40m',   # Yellow
    4: '\x1b[4;93;40m',   # Yellow underline
    5: '\033[0m'          # End codec
}

# Color lambdas
color_title = lambda x: colored(x, 'cyan', 'on_grey')
color_pid_title = lambda x: colored(x, 'red', 'on_cyan')
color_pid = lambda x: colored(x, 'red')
color_sid = lambda x: colored(x, 'yellow')
color_description = lambda x: colored(x, 'white')
color_error = lambda x: colored(x, 'red')
color_warn = lambda x: colored(x, 'yellow')
color_info = lambda x: colored(x, 'cyan')
color_progress_fill = lambda x: colored(x, 'green')
color_progress_remaining = lambda x: colored(x, 'white')
color_progress_percent = lambda x: colored(x, 'green')


def show_cursor(option):
    """Hide or show terminal cursor"""
    if os.name == 'nt':
        import ctypes
        
        class _CursorInfo(ctypes.Structure):
            _fields_ = [("size", ctypes.c_int), ("visible", ctypes.c_byte)]
        
        ci = _CursorInfo()
        handle = ctypes.windll.kernel32.GetStdHandle(-11)
        ctypes.windll.kernel32.GetConsoleCursorInfo(handle, ctypes.byref(ci))
        ci.visible = option
        ctypes.windll.kernel32.SetConsoleCursorInfo(handle, ctypes.byref(ci))
    
    elif os.name == 'posix':
        if option:
            sys.stdout.write("\033[?25h")
        else:
            sys.stdout.write("\033[?25l")
        sys.stdout.flush()


def round_time(seconds):
    """Rounds time duration to human readable format"""
    seconds = seconds % (24 * 3600)
    hour = round(seconds // 3600)
    seconds %= 3600
    minutes = round(seconds // 60)
    seconds = round(seconds % 60)
    
    if hour != 0:
        return f'{hour} hour, {minutes} min. and {seconds} sec.'
    elif minutes != 0:
        return f'{minutes} min. and {seconds} sec.'
    else:
        return f'{seconds} sec.'


def graceful_exit():
    """Exit the program gracefully"""
    show_cursor(True)
    sys.exit()


def sanitizeFileName(local_filename, sep=" "):
    """
    Sanitizes filename to be safe for all filesystems
    Removes symbols that are not kosher on NTFS
    """
    local_filename = re.sub(r"[\.\,\';\"/:<>|?*\n\r\t\x00]", sep, local_filename)
    return local_filename.strip()


def printProgress(iteration, total, prefix='', suffix='', decimals=1, barLength=100, color=True):
    """
    Print console progress bar
    
    Args:
        iteration: Current iteration
        total: Total iterations
        prefix: Prefix string
        suffix: Suffix string
        decimals: Number of decimals in percent
        barLength: Character length of bar
        color: Whether to use colors
    """
    try:
        formatStr = "{0:." + str(decimals) + "f}"
        percents = formatStr.format(100 * (iteration / float(total)))
        filledLength = int(round(barLength * iteration / float(total)))
        
        if color:
            bar = color_progress_fill('=' * filledLength) + color_progress_remaining('-' * (barLength - filledLength))
            sys.stdout.write('\r %s |%s| %s %s' % (prefix, bar, colored(percents + '%', 'green'), suffix))
        else:
            bar = '=' * filledLength + '-' * (barLength - filledLength)
            sys.stdout.write('\r %s |%s| %s %s' % (prefix, bar, percents + '%', suffix))
        
        sys.stdout.flush()
    except:
        pass  # Ignore all errors when printing progress


def download_file(url, local_filename, display_title, keeppartial=False):
    """
    Download a file using requests
    
    Args:
        url: URL to download from
        local_filename: Local file path to save to
        display_title: Title to display in messages
        keeppartial: Keep partial files on error
    
    Returns:
        local_filename on success, None on failure
    """
    try:
        r = requests.get(url, stream=True, timeout=30)
        
        if r.status_code != 200:
            return None
        
        with open(local_filename, 'wb') as f:
            for chunk in r.iter_content(chunk_size=1024):
                if chunk:
                    f.write(chunk)
        
        return local_filename
    
    except Exception as ex:
        print(os.linesep)
        print(ex)
        
        if not keeppartial:
            print(f"Interrupted: Deleting partial file '{os.path.basename(local_filename)}'")
            try:
                os.remove(local_filename)
            except:
                print(f"Could not delete partial file: {local_filename}")
        
        return None


def get_ffmpeg_location():
    """
    Locate the ffmpeg executable in the system's PATH
    
    Returns:
        str: Path to ffmpeg executable
    
    Raises:
        FileNotFoundError: If ffmpeg not found
    """
    import shutil
    ffmpeg_path = shutil.which("ffmpeg")
    if ffmpeg_path:
        return ffmpeg_path
    else:
        raise FileNotFoundError("ffmpeg not found in PATH")


def format_file_size(size_bytes):
    """Format file size in human-readable format"""
    for unit in ['B', 'KB', 'MB', 'GB', 'TB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.1f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.1f} PB"


def rchop(s, suffix):
    """Remove substring from end of string"""
    if not isinstance(suffix, list):
        suffix = [suffix]
    for suff in suffix:
        if suffix and s.endswith(suff):
            return s[:-len(suff)]
    return s

