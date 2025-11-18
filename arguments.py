#!/usr/bin/env python
# coding=utf-8
"""
Command-line argument parser for RUV Downloader
Combined features from ruv-dl and ruvsarpur
"""

import argparse
from utilities import clr

# Sample usage examples
sample_1 = f''' python ruv_downloader.py -i https://ruv.is/spila/content-name/sample/sample -s --plex
    {clr[1]}Downloads in HD with subtitles and Plex-compatible naming{clr[5]}'''

sample_2 = f''' python ruv_downloader.py --find "Kastljós" --plex -s
    {clr[1]}Searches for and downloads shows matching "Kastljós"{clr[5]}'''

sample_3 = f''' python ruv_downloader.py --sid 12345 --list
    {clr[1]}Lists all episodes for series ID 12345{clr[5]}'''

epilog = f' {clr[4]}Examples{clr[5]}: \n {sample_1}\n\n {sample_2}\n\n {sample_3}\n'

usage = f' \n {clr[4]}Usage{clr[5]}:\n  ruv_downloader.py [-i URL | --find KEYWORD | --sid ID | --pid ID] [OPTIONS]'

parser = argparse.ArgumentParser(
    description=usage,
    formatter_class=argparse.RawTextHelpFormatter,
    add_help=False,
    epilog=epilog,
    usage=argparse.SUPPRESS
)

# Search/Input arguments (at least one required)
search_group = parser.add_argument_group(f' {clr[4]}Search/Input (choose one){clr[5]}')
search_group.add_argument(
    '-i', '--input',
    help=f'\t{clr[1]}URL of ruv.is content to download.{clr[5]}',
    metavar='\b',
    type=str
)

search_group.add_argument(
    '-f', '--find',
    help=f'\t{clr[1]}Search for shows by keyword/title.{clr[5]}',
    metavar='\b',
    type=str
)

search_group.add_argument(
    '--sid',
    help=f'\t{clr[1]}Series IDs to download (space-separated).{clr[5]}',
    metavar='\b',
    type=str,
    nargs='+'
)

search_group.add_argument(
    '--pid',
    help=f'\t{clr[1]}Program IDs to download (space-separated).{clr[5]}',
    metavar='\b',
    type=str,
    nargs='+'
)

# Schedule/List arguments
schedule_group = parser.add_argument_group(f' {clr[4]}Schedule & Listing{clr[5]}')

schedule_group.add_argument(
    '--refresh',
    action='store_true',
    help=f'{clr[1]}Refresh the TV schedule from RÚV.{clr[5]}'
)

schedule_group.add_argument(
    '--list',
    action='store_true',
    help=f'{clr[1]}List matching shows without downloading.{clr[5]}'
)

schedule_group.add_argument(
    '--new',
    action='store_true',
    help=f'{clr[1]}Filter to only show new/first episodes.{clr[5]}'
)

schedule_group.add_argument(
    '--desc',
    action='store_true',
    help=f'{clr[1]}Show descriptions when listing.{clr[5]}'
)

# Quality and output arguments
output_group = parser.add_argument_group(f' {clr[4]}Quality & Output{clr[5]}')

output_group.add_argument(
    '-q', '--quality',
    type=str,
    choices=['HD1080', 'HD720', 'Normal'],
    default='HD1080',
    metavar='\b',
    help=f'''\t{clr[1]}HD1080 = 3600kbps  1920x1080 (default)
HD720  = 2400kbps  1280x720
Normal = 1200kbps  852x480{clr[5]}'''
)

output_group.add_argument(
    '-r', '--resolution',
    type=str,
    metavar='\b',
    help=f'''\t{clr[1]}Legacy: 1=HD1080, 2=HD720, 3=Normal{clr[5]}'''
)

output_group.add_argument(
    '-o', '--output',
    type=str,
    metavar='\b',
    help=f'\t{clr[1]}Output directory for downloaded files.{clr[5]}'
)

output_group.add_argument(
    '--originaltitle',
    action='store_true',
    help=f'{clr[1]}Include original title in filename.{clr[5]}'
)

output_group.add_argument(
    '--suffix',
    type=str,
    metavar='\b',
    default='',
    help=f'\t{clr[1]}Optional suffix to append to filenames.{clr[5]}'
)

output_group.add_argument(
    '--plex',
    action='store_true',
    help=f'{clr[1]}Use Plex-compatible folder structure and naming.{clr[5]}'
)

# Download options
download_group = parser.add_argument_group(f' {clr[4]}Download Options{clr[5]}')

download_group.add_argument(
    '-s', '--subtitles',
    action='store_true',
    help=f'{clr[1]}Download subtitle files if available.{clr[5]}'
)

download_group.add_argument(
    '--novideo',
    action='store_true',
    help=f'{clr[1]}Only download metadata, posters, and subtitles.{clr[5]}'
)

download_group.add_argument(
    '--nometadata',
    action='store_true',
    help=f'{clr[1]}Skip embedding metadata in video file.{clr[5]}'
)

download_group.add_argument(
    '--force',
    action='store_true',
    help=f'{clr[1]}Force re-download even if already recorded.{clr[5]}'
)

download_group.add_argument(
    '--checklocal',
    action='store_true',
    help=f'{clr[1]}Check if file exists locally and mark as recorded.{clr[5]}'
)

download_group.add_argument(
    '--keeppartial',
    action='store_true',
    help=f'{clr[1]}Keep partially downloaded files on error.{clr[5]}'
)

# System options
system_group = parser.add_argument_group(f' {clr[4]}System Options{clr[5]}')

system_group.add_argument(
    '-p', '--portable',
    action='store_true',
    help=f'{clr[1]}Save logs in current directory instead of home.{clr[5]}'
)

system_group.add_argument(
    '--ffmpeg',
    type=str,
    metavar='\b',
    help=f'\t{clr[1]}Specify path to ffmpeg if not in $PATH.{clr[5]}'
)

system_group.add_argument(
    '-d', '--debug',
    action='store_true',
    help=f'{clr[1]}Print debugging information.{clr[5]}'
)

system_group.add_argument(
    "-h", "--help",
    action="help",
    help=f'{clr[1]}Show this help message and exit.{clr[5]}'
)

args = parser.parse_args()

