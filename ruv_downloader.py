#!/usr/bin/env python
# coding=utf-8
__version__ = "2.0.0"
"""
RUV Downloader - Combined ruv-dl's working API with ruvsarpur's powerful features

Features:
- Working API lookups (from ruv-dl)
- Keyword search (from ruvsarpur)
- Series/Program ID search (from ruvsarpur)
- Batch downloads (from ruvsarpur)
- Plex compatibility (from ruvsarpur)
- Metadata & posters (from ruvsarpur)

Author: Combined from ruv-dl and ruvsarpur projects
"""

import sys
import os
import re
import time
import datetime
import subprocess
import shutil
import traceback
from pathlib import Path
import json
import glob

# Colorized output
from colorama import init, deinit
from termcolor import colored

# Import our modules
from utilities import (
    clr, show_cursor, round_time, graceful_exit,
    sanitizeFileName, printProgress, download_file,
    color_title, color_error, color_warn, color_info,
    color_pid, color_sid, color_description
)

from ruv_api import (
    get_program_by_url, get_series_by_id, get_program_by_id,
    get_vod_schedule, search_schedule, search_direct, parse_series_to_schedule
)

from arguments import args

# Configuration
LOG_DIR = "{0}/{1}".format(os.path.expanduser('~'), '.ruv_downloader')
PREV_LOG_FILE = 'prevrecorded.log'
TV_SCHEDULE_FILE = 'tvschedule.json'

# Quality settings (resolution index to name mapping)
QUALITY_MAP = {
    '1': 'HD1080',
    '2': 'HD720',
    '3': 'Normal'
}

QUALITY_SETTINGS = {
    'HD1080': {'index': 0, 'name': 'HD1080 (3600kbps)', 'bitrate': '3600'},
    'HD720': {'index': 1, 'name': 'HD720 (2400kbps)', 'bitrate': '2400'},
    'Normal': {'index': 2, 'name': 'Normal (1200kbps)', 'bitrate': '1200'}
}


def get_config_file_path(portable, filename):
    """Get full path for config files"""
    if portable:
        return f"./{filename}"
    return f"{LOG_DIR}/{filename}"


def load_previous_recordings(log_file):
    """Load list of previously recorded program IDs"""
    if Path(log_file).exists():
        with open(log_file, 'r') as f:
            return [line.strip() for line in f.readlines()]
    return []


def save_recorded_pid(pid, log_file):
    """Save a program ID as recorded"""
    os.makedirs(os.path.dirname(log_file), exist_ok=True)
    with open(log_file, 'a') as f:
        f.write(f"{pid}\n")


def load_schedule(schedule_file):
    """Load cached TV schedule"""
    try:
        if Path(schedule_file).exists():
            with open(schedule_file, 'r', encoding='utf-8') as f:
                return json.load(f)
    except Exception as e:
        print(color_warn(f"Could not load schedule: {e}"))
    return None


def save_schedule(schedule, schedule_file):
    """Save TV schedule to cache"""
    try:
        os.makedirs(os.path.dirname(schedule_file), exist_ok=True)
        schedule['date'] = datetime.date.today().strftime('%Y-%m-%d')
        
        with open(schedule_file, 'w', encoding='utf-8') as f:
            json.dump(schedule, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(color_warn(f"Could not save schedule: {e}"))


def print_show_details(show, show_desc=False):
    """Print show details for listing"""
    if 'pid' not in show:
        return
    
    title = show.get('title', 'Unknown')
    pid = show.get('pid', '')
    sid = show.get('sid', '')
    showtime = show.get('showtime', '')[:16] if show.get('showtime') else 'Unknown'
    
    print(color_pid(pid) + ": " + color_title(title))
    print(color_sid(sid.rjust(7)) + f": Sýnt {showtime}")
    
    if show_desc and 'desc' in show and show['desc']:
        import textwrap
        for line in textwrap.wrap(show['desc'], width=60):
            print("           " + color_description(line))
    
    print("")


def ffmpeg_check(ffmpeg_loc=None):
    """Check if ffmpeg is available"""
    if ffmpeg_loc and os.path.exists(ffmpeg_loc):
        os.environ['PATH'] += os.pathsep + ffmpeg_loc
    
    if shutil.which('ffmpeg') is None or shutil.which('ffprobe') is None:
        print(color_error('\n Could not locate ffmpeg/ffprobe in $PATH.'))
        print(' Install ffmpeg or use --ffmpeg to specify location.')
        graceful_exit()
    
    return shutil.which('ffmpeg')


def get_hls_stream_indices(content_url, resolution_index):
    """Use ffprobe to detect available video/audio streams"""
    cmd = [
        'ffprobe', '-v', 'error',
        '-show_entries', 'stream=index,codec_type,width,height',
        '-of', 'csv=p=0', content_url
    ]
    
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    out, err = process.communicate()
    
    if process.returncode != 0:
        return None, None
    
    videos = []
    audios = []
    
    for line in out.strip().splitlines():
        parts = line.split(',')
        if len(parts) < 2:
            continue
        
        try:
            idx = int(parts[0])
        except ValueError:
            continue
        
        codec_type = parts[1].strip()
        
        if codec_type == 'video':
            width = height = 0
            if len(parts) >= 4:
                try:
                    width = int(parts[2])
                    height = int(parts[3])
                except ValueError:
                    pass
            pixels = width * height
            videos.append((idx, pixels))
        elif codec_type == 'audio':
            audios.append(idx)
    
    if not videos and not audios:
        return None, None
    
    audio_idx = audios[0] if audios else None
    
    if not videos:
        return None, audio_idx
    
    videos.sort(key=lambda x: x[1])
    resolution_index = max(0, min(resolution_index, len(videos) - 1))
    video_idx = videos[resolution_index][0]
    
    return video_idx, audio_idx


def get_media_duration(content_url):
    """Get media duration using ffprobe"""
    cmd = ['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
           '-of', 'default=noprint_wrappers=1:nokey=1', content_url]
    
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, universal_newlines=True)
    out_lines = process.stdout.readlines()
    err_lines = process.stderr.readlines()
    
    if not out_lines:
        if any('403 Forbidden' in line for line in err_lines):
            print(color_error('\n Content is geoblocked or not available.'))
        return None
    
    return float(out_lines[0])


def create_local_filename(item, use_plex=False, suffix="", include_original=False):
    """Create local filename with optional Plex formatting"""
    title = sanitizeFileName(item.get('title', 'Unknown'))
    series_title = sanitizeFileName(item.get('series_title', title))
    
    if use_plex:
        # Plex formatting
        original_title = f" ({sanitizeFileName(item['original-title'])})" if include_original and item.get('original-title') else ""
        
        if item.get('is_movie') or item.get('is_docu'):
            # Movie format
            if 'ep_num' in item and 'ep_total' in item and int(item['ep_total']) > 1:
                return f"{series_title}{suffix}{os.sep}{series_title}{original_title}{suffix} - part{str(item['ep_num']).zfill(2)}.mp4"
            else:
                return f"{series_title}{suffix}{os.sep}{series_title}{original_title}{suffix}.mp4"
        
        elif item.get('is_sport'):
            # Sport format
            formatted_date = f"{item['showtime'][8:10]}.{item['showtime'][5:7]}.{item['showtime'][:4]}"
            return f"{series_title}{os.sep}Season 01{os.sep}{title.replace(':', '.')}{suffix}.mp4"
        
        elif 'ep_num' in item and 'ep_total' in item:
            # TV series format
            season = str(item.get('season_num', '1')).zfill(2)
            episode = str(item['ep_num']).zfill(2)
            return f"{series_title}{os.sep}Season {season}{os.sep}{series_title}{original_title} - s{season}e{episode}{suffix}.mp4"
        
        else:
            # Single episode or special
            showtime = item.get('showtime', '')[:10]
            pid = item.get('pid', '')
            return f"{series_title}{os.sep}{series_title}{original_title} - {showtime} - [{pid}]{suffix}.mp4"
    
    else:
        # Simple format
        if 'ep_num' in item:
            return f"{title}{suffix}.mp4"
        else:
            showtime = item.get('showtime', '')[:10]
            pid = item.get('pid', '')
            return f"{title} - {showtime} ({pid}){suffix}.mp4"


def download_video(item, local_filename, quality, disable_metadata=False):
    """Download video using ffmpeg"""
    content_url = item.get('content_url')
    if not content_url:
        print(color_error("No download URL available"))
        return False
    
    media_duration = get_media_duration(content_url)
    if media_duration is None:
        return False
    
    is_hls = content_url.endswith('.m3u8')
    resolution_index = QUALITY_SETTINGS[quality]['index']
    
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-stats', '-i', content_url]
    
    if is_hls:
        v_idx, a_idx = get_hls_stream_indices(content_url, resolution_index)
        if v_idx is not None:
            cmd.extend(['-map', f'0:{v_idx}'])
        if a_idx is not None:
            cmd.extend(['-map', f'0:{a_idx}'])
        cmd.extend(['-c:v', 'copy', '-c:a', 'copy', '-async', '1'])
    else:
        cmd.extend(['-c', 'copy'])
    
    if not disable_metadata:
        cmd.extend([
            '-metadata', f'title={item.get("title", "")}',
            '-metadata', f'comment=RUV pid:{item.get("pid", "")}',
            '-metadata', f'description={item.get("desc", "")[:200]}'
        ])
    
    cmd.append(local_filename)
    
    print(f'\n Downloading {clr[3]}{item.get("title", "")}{clr[5]}...')
    
    process = subprocess.Popen(cmd, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, universal_newlines=True)
    start_time = time.time()
    
    for line in process.stdout:
        if 'time=' not in line:
            continue
        
        try:
            time_str = line.split('time=')[1][:8]
            h, m, s = time_str.split(':')
            seconds_done = int(datetime.timedelta(hours=int(h), minutes=int(m), seconds=int(s)).total_seconds())
            
            bar_len = 50
            filled_len = int(round(bar_len * seconds_done / float(media_duration)))
            percents = round(100.0 * seconds_done / float(media_duration), 1)
            bar = f'{clr[1]}#{clr[5]}' * filled_len + f'{clr[1]}-{clr[5]}' * (bar_len - filled_len)
            
            eta = 'Unknown'
            if 'speed=' in line:
                speed_part = line.split('speed=')[1].split('x')[0].strip()
                if speed_part not in ['', 'N/A']:
                    try:
                        speed = float(speed_part)
                        if speed > 0:
                            eta = round_time((media_duration - seconds_done) / speed)
                    except:
                        pass
            
            print(f'\x1b[2K [{bar}] {percents}% | ETA: {eta}', end='\r')
        except:
            continue
    
    process.wait()
    print('\r\033[K', end='')
    
    if process.returncode != 0:
        print(color_error(f'\nDownload failed (ffmpeg error {process.returncode})'))
        return False
    
    duration = round_time(time.time() - start_time)
    print(f'\r\033[K')
    print(f' {clr[2]}Download completed in {duration}{clr[5]}')
    
    return True


def download_posters(item, local_filename, output_path):
    """Download poster artwork"""
    filepath = Path(local_filename)
    
    if item.get('portrait_image') or item.get('series_image'):
        poster_url = item.get('portrait_image') or item.get('series_image')
        poster_dir = filepath.parent
        
        if not poster_dir.samefile(output_path):
            poster_file = poster_dir / "poster.jpg"
            if poster_url:
                try:
                    download_file(poster_url, str(poster_file), "Poster")
                    print(f" Poster downloaded")
                except:
                    pass
    
    if item.get('episode_image'):
        episode_poster = str(filepath).replace('.mp4', '.jpg')
        try:
            download_file(item['episode_image'], episode_poster, "Episode artwork")
            print(f" Episode poster downloaded")
        except:
            pass


def download_subtitles(item, local_filename):
    """Download and convert subtitle files"""
    if not item.get('subtitles'):
        return
    
    for subtitle in item['subtitles']:
        subtitle_file = str(local_filename).replace('.mp4', f".{subtitle['name']}.vtt")
        try:
            download_file(subtitle['value'], subtitle_file, f"{subtitle['name']} subtitles")
            
            srt_file = subtitle_file.replace('.vtt', '.srt')
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', subtitle_file, srt_file], check=True)
            os.remove(subtitle_file)
            print(f" Subtitles downloaded: {subtitle['name']}")
        except:
            pass


def is_file_unique(local_filename):
    """Check if file already exists"""
    search_pattern = local_filename.split(".mp4")[0] + "*.mp4"
    return not glob.glob(search_pattern)


def main():
    """Main execution function"""
    show_cursor(False)
    
    if os.name == 'nt':
        os.system('color')
    
    init()  # Initialize colorama
    
    print(f"\n{color_title('RUV Downloader')} v{__version__}")
    print("Working API + Advanced Features")
    print("="*60)
    
    # Check ffmpeg
    ffmpeg_check(args.ffmpeg)
    
    # Setup paths
    log_file = get_config_file_path(args.portable, PREV_LOG_FILE)
    schedule_file = get_config_file_path(args.portable, TV_SCHEDULE_FILE)
    
    # Load previous recordings
    previously_recorded = load_previous_recordings(log_file)
    
    # Determine quality
    quality = args.quality
    if args.resolution:
        quality = QUALITY_MAP.get(args.resolution, 'HD1080')
    
    # Handle different modes
    if args.input:
        # Single URL mode (like ruv-dl)
        ruv_data = get_program_by_url(args.input)
        if not ruv_data:
            print(color_error("\nFailed to fetch data. Check URL and try again."))
            graceful_exit()
        
        # Create a mini-schedule with just this item
        schedule = {}
        parse_series_to_schedule(ruv_data, schedule)
        download_list = list(schedule.values())
    
    else:
        # Search/batch mode (like ruvsarpur)
        # Try to use cached schedule if available, otherwise query directly
        schedule = load_schedule(schedule_file)
        
        if args.refresh:
            # User explicitly wants to refresh cache
            print(color_info("Refreshing schedule cache..."))
            schedule = get_vod_schedule(schedule)
            save_schedule(schedule, schedule_file)
            # Search the cached schedule
            download_list = search_schedule(
                schedule,
                keyword=args.find,
                series_ids=args.sid,
                program_ids=args.pid
            )
        elif schedule:
            # Use cached schedule
            print(color_info("Using cached schedule..."))
            download_list = search_schedule(
                schedule,
                keyword=args.find,
                series_ids=args.sid,
                program_ids=args.pid
            )
        else:
            # No cache available - query directly
            print(color_info("No cache found. Querying RÚV API directly..."))
            download_list = search_direct(
                keyword=args.find,
                series_ids=args.sid,
                program_ids=args.pid
            )
        
        # Filter by new episodes only
        if args.new:
            download_list = [item for item in download_list 
                           if item.get('ep_num') == '1' and item.get('ep_total') and int(item['ep_total']) > 1]
        
        if not download_list:
            print(color_warn(f"\nNo matches found"))
            if not (args.find or args.sid or args.pid):
                print("Use --find, --sid, or --pid to search, or -i for direct URL")
            graceful_exit()
        
        print(f"\n{color_info('Found')} {len(download_list)} show(s)")
    
    # List mode - just show results
    if args.list:
        for item in download_list:
            print_show_details(item, args.desc)
        graceful_exit()
    
    # Download mode
    curr_item = 1
    total_items = len(download_list)
    
    for item in download_list:
        local_filename = create_local_filename(item, args.plex, args.suffix, args.originaltitle)
        
        if args.output:
            os.makedirs(args.output, exist_ok=True)
            local_filename = os.path.join(args.output, local_filename)
        
        Path(local_filename).parent.mkdir(parents=True, exist_ok=True)
        
        display_title = f"{curr_item} of {total_items}: {item.get('title', 'Unknown')}"
        curr_item += 1
        
        # Check if already downloaded
        if not args.force and item['pid'] in previously_recorded:
            print(f"\n{color_warn('Already recorded')}: {display_title}")
            continue
        
        # Check if file exists
        if not args.force and not args.checklocal and not is_file_unique(local_filename):
            print(f"\n{color_warn('File exists')}: {local_filename}")
            continue
        
        if args.checklocal and not is_file_unique(local_filename):
            print(f"\n{color_info('Found locally')}: {display_title}")
            save_recorded_pid(item['pid'], log_file)
            continue
        
        print(f"\n{color_title(display_title)}")
        print(f"Output: {local_filename}")
        print(f"Quality: {QUALITY_SETTINGS[quality]['name']}")
        
        # Download video
        if not args.novideo:
            success = download_video(item, local_filename, quality, args.nometadata)
            
            if not success:
                print(color_error("Download failed!"))
                continue
            
            save_recorded_pid(item['pid'], log_file)
        
        # Download extras
        if args.plex:
            output_path = Path(args.output) if args.output else Path('.')
            download_posters(item, local_filename, output_path)
        
        if args.subtitles:
            download_subtitles(item, local_filename)
    
    print(f"\n{color_info('All done!')}")
    graceful_exit()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print('\n\n Exiting...')
        graceful_exit()
    except Exception as e:
        print(f"\n{color_error('Error:')}")
        print(traceback.format_exc())
        graceful_exit()
    finally:
        deinit()
