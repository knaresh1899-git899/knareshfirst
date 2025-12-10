#!/usr/bin/env python3
import os, sys, time, subprocess, shutil

def find_chrome_windows():
    p1 = os.path.join(os.environ.get('ProgramFiles',''), 'Google', 'Chrome', 'Application', 'chrome.exe')
    p2 = os.path.join(os.environ.get('ProgramFiles(x86)',''), 'Google', 'Chrome', 'Application', 'chrome.exe')
    for p in (p1, p2):
        if p and os.path.exists(p):
            return p
    # fallback to PATH
    return shutil.which('chrome') or shutil.which('google-chrome') or shutil.which('google-chrome-stable')

def open_url(url: str) -> None:
    try:
        if os.name == 'nt':
            chrome = find_chrome_windows()
            if chrome:
                subprocess.Popen([chrome, url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                # default browser
                os.startfile(url)
        elif sys.platform == 'darwin':
            # prefer explicit Chrome app, else open default
            chrome_app = shutil.which('google-chrome')
            if chrome_app:
                subprocess.Popen(['open', '-a', 'Google Chrome', url])
            else:
                subprocess.Popen(['open', url])
        else:
            chrome = shutil.which('google-chrome') or shutil.which('google-chrome-stable') or shutil.which('chrome')
            if chrome:
                subprocess.Popen([chrome, url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            else:
                subprocess.Popen(['xdg-open', url], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    except Exception as e:
        print(f"Error opening {url}: {e}")

def main(argv=None):
    import argparse
    parser = argparse.ArgumentParser(description='Open YouTube then Google (optionally in Chrome).')
    parser.add_argument('--auto', action='store_true', help='Run non-interactively: open YouTube, wait, then open Google')
    parser.add_argument('--delay', type=int, default=10000, help='Delay on YouTube in milliseconds (default 10000)')
    args = parser.parse_args(argv)

    if args.auto:
        ms = max(0, args.delay)
        print(f"Auto mode: opening YouTube for {ms/1000.0}s...")
        open_url('https://www.youtube.com')
        time.sleep(ms/1000.0)
        print('Opening Google...')
        open_url('https://www.google.com')
        return

    ans = input('Open YouTube? (y/N): ').strip().lower()
    if ans in ('y', 'yes'):
        open_url('https://www.youtube.com')
    else:
        print('No action')
        return

    ans2 = input('Close YouTube and open Google? (y/N): ').strip().lower()
    if ans2 in ('y', 'yes'):
        # cannot reliably close a browser tab without automation; open Google instead
        open_url('https://www.google.com')
        print('Opened Google. Please close the YouTube tab manually if needed.')
    else:
        print('No navigation performed.')

if __name__ == '__main__':
    main()
