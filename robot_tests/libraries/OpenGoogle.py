"""
OpenGoogle Robot Library
Provides simple keywords to open URLs (prefers Chrome) and to open YouTube then Google after a delay.
"""
from typing import Optional
import os
import subprocess
import shutil
import time
from pathlib import Path

class OpenGoogle:
    ROBOT_LIBRARY_SCOPE = 'GLOBAL'

    def _chrome_path_windows(self) -> Optional[str]:
        p1 = Path(os.environ.get('ProgramFiles', '')) / 'Google' / 'Chrome' / 'Application' / 'chrome.exe'
        p2 = Path(os.environ.get('ProgramFiles(x86)', '')) / 'Google' / 'Chrome' / 'Application' / 'chrome.exe'
        if p1.exists():
            return str(p1)
        if p2.exists():
            return str(p2)
        # fallback to PATH
        return shutil.which('chrome') or shutil.which('google-chrome') or shutil.which('google-chrome-stable')

    def _open_cmd(self, url: str) -> list:
        """Return a command list that will open the given URL on the current OS."""
        if os.name == 'nt':
            chrome = self._chrome_path_windows()
            if chrome:
                return [chrome, url]
            # fallback to start which opens default browser; `start` is a shell builtin so use cmd.exe
            return ['cmd', '/c', 'start', '', url]
        if sys_platform := getattr(os, 'name', None):
            # For macOS
            if sys_platform == 'posix' and 'darwin' in os.uname().sysname.lower():
                return ['open', '-a', 'Google Chrome', url]
        # For Linux/other posix
        chrome = shutil.which('google-chrome') or shutil.which('google-chrome-stable') or shutil.which('chrome')
        if chrome:
            return [chrome, url]
        return ['xdg-open', url]

    def open_url(self, url: str):
        """Open the specified URL in Chrome if available, otherwise in system default browser.

        Example:
            Open Url    https://www.google.com
        """
        cmd = self._open_cmd(url)
        try:
            # Use Popen so Robot test continues; do not wait for browser to exit
            subprocess.Popen(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, shell=False)
        except Exception as e:
            raise RuntimeError(f"Failed to open URL {url}: {e}")

    def open_youtube_then_google(self, delay_seconds: Optional[float]=10):
        """Open YouTube, wait for `delay_seconds`, then open Google.

        Example:
            Open Youtube Then Google    15
        """
        try:
            self.open_url('https://www.youtube.com')
            # ensure numeric
            wait = float(delay_seconds) if delay_seconds is not None else 10.0
            time.sleep(wait)
            self.open_url('https://www.google.com')
        except Exception as e:
            raise RuntimeError(f"Failed to perform flow: {e}")
