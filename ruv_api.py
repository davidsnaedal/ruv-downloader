#!/usr/bin/env python
# coding=utf-8
"""
RÚV API Module - Uses ruv-dl's working API methods with ruvsarpur's features
This module handles all communication with RÚV's API
"""

import requests
import re
from requests.adapters import HTTPAdapter
try:
    from requests.packages.urllib3.util.retry import Retry
except ImportError:
    from urllib3.util.retry import Retry

from utilities import printProgress, color_title, color_warn, color_info


def create_retry_session(retries=5):
    """Creates a retry session for HTTP requests"""
    session = requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=0.3,
        status_forcelist=(500, 502, 504)
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount('http://', adapter)
    session.mount('https://', adapter)
    return session


def get_program_by_url(url):
    """
    Get program data from a RÚV URL using ruv-dl's working method
    
    Args:
        url: RÚV URL (various formats supported)
    
    Returns:
        dict: Program data or None if failed
    """
    try:
        # Extract content IDs from URL (supports multiple formats)
        content_ids = url.replace('?ep=', '/').split('/')[-2:]
        api_url = f'https://api.ruv.is/api/programs/program/{"/".join(content_ids)}'
        
        data = create_retry_session().get(api_url, timeout=10)
        data.raise_for_status()
        ruv_data = data.json()
        
        if 'episodes' not in ruv_data or len(ruv_data['episodes']) == 0:
            return None
        
        return ruv_data
    
    except Exception as e:
        print(f"Error fetching program: {e}")
        return None


def get_series_by_id(series_id):
    """
    Get all episodes for a series using ruv-dl's working API method
    
    Args:
        series_id: Series ID (sid)
    
    Returns:
        dict: Series data with all episodes
    """
    try:
        api_url = f'https://api.ruv.is/api/programs/program/{series_id}/all'
        
        response = create_retry_session().get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if response.status_code != 200 or not data or 'episodes' not in data:
            return None
        
        return data
    
    except Exception as e:
        print(f"Error fetching series {series_id}: {e}")
        return None


def get_program_by_id(program_id):
    """
    Get a specific program by its program ID
    
    Args:
        program_id: Program ID (pid)
    
    Returns:
        dict: Program data
    """
    try:
        # Try to get it as a standalone program
        api_url = f'https://api.ruv.is/api/programs/program/{program_id}'
        
        response = create_retry_session().get(api_url, timeout=10)
        response.raise_for_status()
        data = response.json()
        
        if 'episodes' in data and len(data['episodes']) > 0:
            return data
        
        return None
    
    except Exception as e:
        print(f"Error fetching program {program_id}: {e}")
        return None


def get_featured_programs():
    """
    Get all featured/available programs from RÚV
    This replaces ruvsarpur's broken GraphQL queries
    
    Returns:
        list: List of program objects
    """
    try:
        api_url = 'https://api.ruv.is/api/programs/featured/tv'
        response = create_retry_session().get(api_url, timeout=15)
        
        if response.status_code != 200:
            return []
        
        data = response.json()
        
        if 'panels' not in data:
            return []
        
        # Combine all programs from all panels
        programs = []
        for panel in data['panels']:
            if 'programs' in panel:
                programs.extend(panel['programs'])
        
        # Remove duplicates based on ID
        unique_programs = list({p['id']: p for p in programs if 'id' in p}.values())
        
        return unique_programs
    
    except Exception as e:
        print(f"Error fetching featured programs: {e}")
        return []


def get_vod_schedule(existing_schedule=None):
    """
    Download the full VOD schedule using ruv-dl's working API
    This is ruvsarpur's getVodSchedule but with working API calls
    
    Args:
        existing_schedule: Existing schedule dict to update (optional)
    
    Returns:
        dict: Schedule dictionary with all programs keyed by pid
    """
    schedule = existing_schedule if existing_schedule else {}
    
    # Get all featured programs
    print(color_title('Downloading VOD schedule from RÚV...'))
    programs = get_featured_programs()
    
    if not programs:
        print(color_warn("No programs found"))
        return schedule
    
    # Filter to only those with available episodes
    programs = [p for p in programs if 'web_available_episodes' in p and p['web_available_episodes'] > 0]
    
    total = len(programs)
    completed = 0
    
    print(f"{color_title('Found')} {total} series available")
    printProgress(completed, total, prefix='Reading:', suffix='', barLength=25)
    
    # Get details for each series
    for program in programs:
        completed += 1
        series_id = program['id']
        
        # Get full series data with all episodes
        series_data = get_series_by_id(series_id)
        
        if not series_data or 'episodes' not in series_data:
            printProgress(completed, total, prefix='Reading:', suffix='', barLength=25)
            continue
        
        # Parse and add episodes to schedule
        episodes_added = parse_series_to_schedule(series_data, schedule)
        
        printProgress(completed, total, prefix='Reading:', suffix='', barLength=25)
    
    print()  # New line after progress bar
    print(f"Schedule downloaded: {len(schedule)} episodes available")
    
    return schedule


def parse_series_to_schedule(series_data, schedule):
    """
    Parse series data and add episodes to schedule
    Uses ruvsarpur's parsing logic but with ruv-dl's data format
    
    Args:
        series_data: Series data from API
        schedule: Schedule dict to add to
    
    Returns:
        int: Number of episodes added
    """
    if not series_data or 'episodes' not in series_data:
        return 0
    
    added = 0
    series_title = series_data.get('title', 'Unknown')
    series_desc = series_data.get('description') or ''  # Handle None values
    if isinstance(series_desc, list):
        series_desc = ' '.join(series_desc)
    
    series_image = series_data.get('image')
    portrait_image = series_data.get('portrait_image')
    foreign_title = series_data.get('foreign_title')
    series_id = series_data.get('id')
    
    # Detect content type from categories
    categories = series_data.get('categories', [])
    cat_slugs = [c.get('slug', '') for c in categories if isinstance(c, dict)]
    
    is_movie = 'kvikmyndir' in cat_slugs and 'leiknir-thaettir' not in cat_slugs
    is_documentary = 'heimildarmyndir' in cat_slugs
    is_sport = 'ithrottir' in cat_slugs
    
    # Process each episode
    for episode in series_data['episodes']:
        entry = {}
        
        # Basic info
        entry['pid'] = str(episode.get('id', ''))
        entry['sid'] = str(series_id)
        entry['title'] = series_title
        entry['series_title'] = series_title
        entry['series_desc'] = series_desc
        entry['series_image'] = series_image
        entry['portrait_image'] = portrait_image
        entry['original-title'] = foreign_title
        
        # Episode specific
        episode_title = episode.get('title') or ''  # Handle None values
        entry['episode_title'] = episode_title if episode_title else series_title
        entry['episode_image'] = episode.get('image')
        entry['desc'] = episode.get('description') or ''  # Handle None values
        if isinstance(entry['desc'], list):
            entry['desc'] = ' '.join(entry['desc'])
        
        # Media info
        entry['content_url'] = episode.get('file')
        entry['showtime'] = episode.get('firstrun', '')
        entry['duration'] = episode.get('duration', 0)
        
        # Subtitles
        entry['subtitle_url'] = episode.get('subtitles_url')
        entry['subtitles'] = []
        if 'subtitles' in episode and episode['subtitles']:
            for name, url in episode['subtitles'].items():
                if url:
                    entry['subtitles'].append({'name': name, 'value': url})
        
        # Content type flags
        entry['is_movie'] = is_movie
        entry['is_docu'] = is_documentary
        entry['is_sport'] = is_sport
        entry['categories'] = [c.get('title', '') for c in categories if isinstance(c, dict)]
        
        # Multi-episode detection
        entry['multiple_episodes'] = series_data.get('multiple_episodes', False)
        
        # Try to extract episode number from title (only if we have a title)
        if episode_title:
            ep_match = re.search(r'(\d+) af (\d+)', episode_title)
        else:
            ep_match = None
        if ep_match:
            entry['ep_num'] = ep_match.group(1)
            entry['ep_total'] = ep_match.group(2)
        elif 'number' in episode:
            entry['ep_num'] = str(episode['number'])
            entry['ep_total'] = str(len(series_data['episodes']))
        
        # Season detection (basic)
        entry['season_num'] = '1'
        if ' 2' in series_title or ' II' in series_title:
            entry['season_num'] = '2'
        elif ' 3' in series_title or ' III' in series_title:
            entry['season_num'] = '3'
        
        # Add to schedule
        schedule[entry['pid']] = entry
        added += 1
    
    return added


def search_direct(keyword=None, series_ids=None, program_ids=None):
    """
    Search RÚV API directly without requiring a cached schedule
    
    Args:
        keyword: Keyword to search for (optional)
        series_ids: List of series IDs to filter by (optional)
        program_ids: List of program IDs to filter by (optional)
    
    Returns:
        list: List of matching items
    """
    from fuzzywuzzy import fuzz
    
    matches = []
    
    # Handle program IDs directly
    if program_ids:
        print(color_title(f"Fetching {len(program_ids)} program(s) directly..."))
        for pid in program_ids:
            # Try to get as a standalone program first
            program_data = get_program_by_id(pid)
            if program_data:
                temp_schedule = {}
                parse_series_to_schedule(program_data, temp_schedule)
                if pid in temp_schedule:
                    matches.append(temp_schedule[pid])
                    continue
            
            # If not found, might be part of a series - try to find it
            # This is a fallback - we'd need to search all series
            print(color_warn(f"Could not find program {pid} directly"))
    
    # Handle series IDs directly
    if series_ids:
        print(color_title(f"Fetching {len(series_ids)} series directly..."))
        for sid in series_ids:
            series_data = get_series_by_id(sid)
            if series_data:
                temp_schedule = {}
                parse_series_to_schedule(series_data, temp_schedule)
                matches.extend(temp_schedule.values())
    
    # Handle keyword search - query featured programs and filter
    if keyword:
        print(color_title(f"Searching for '{keyword}'..."))
        keyword_lower = keyword.lower()
        
        # Get featured programs
        programs = get_featured_programs()
        print(f"Checking {len(programs)} programs...")
        
        matching_series_ids = []
        
        # First pass: find matching series
        for program in programs:
            title = (program.get('title') or '').lower()
            if fuzz.partial_ratio(keyword_lower, title) > 85:
                matching_series_ids.append(program['id'])
        
        # Second pass: get full details for matching series
        for sid in matching_series_ids:
            series_data = get_series_by_id(sid)
            if series_data:
                temp_schedule = {}
                parse_series_to_schedule(series_data, temp_schedule)
                
                # Filter episodes within the series
                for item in temp_schedule.values():
                    item_title = (item.get('title') or '').lower()
                    series_title = (item.get('series_title') or '').lower()
                    original_title = (item.get('original-title') or '').lower()
                    desc = (item.get('desc') or '').lower()
                    
                    if (fuzz.partial_ratio(keyword_lower, item_title) > 85 or
                        fuzz.partial_ratio(keyword_lower, series_title) > 85 or
                        fuzz.partial_ratio(keyword_lower, original_title) > 85 or
                        fuzz.partial_ratio(keyword_lower, desc) > 70):
                        matches.append(item)
    
    return matches


def search_schedule(schedule, keyword=None, series_ids=None, program_ids=None):
    """
    Search the cached schedule for matching items
    
    Args:
        schedule: Schedule dictionary
        keyword: Keyword to search for (optional)
        series_ids: List of series IDs to filter by (optional)
        program_ids: List of program IDs to filter by (optional)
    
    Returns:
        list: List of matching items
    """
    from fuzzywuzzy import fuzz
    
    matches = []
    
    for pid, item in schedule.items():
        if pid == 'date':  # Skip metadata
            continue
        
        # Filter by series ID
        if series_ids and item.get('sid') in series_ids:
            matches.append(item)
            continue
        
        # Filter by program ID
        if program_ids and item.get('pid') in program_ids:
            matches.append(item)
            continue
        
        # Search by keyword
        if keyword:
            # Check various fields (handle None values)
            keyword_lower = keyword.lower()
            
            if fuzz.partial_ratio(keyword_lower, (item.get('title') or '').lower()) > 85:
                matches.append(item)
            elif fuzz.partial_ratio(keyword_lower, (item.get('series_title') or '').lower()) > 85:
                matches.append(item)
            elif fuzz.partial_ratio(keyword_lower, (item.get('original-title') or '').lower()) > 85:
                matches.append(item)
            elif fuzz.partial_ratio(keyword_lower, (item.get('desc') or '').lower()) > 70:
                matches.append(item)
    
    return matches

