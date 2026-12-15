"""One-command downloader and NEW-VINTAGE research calculation (requires internet)."""
from __future__ import annotations
import subprocess,sys
from pathlib import Path
from datetime import datetime,timezone
BASE=Path(__file__).resolve().parent

def main():
 stamp=datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%SZ')
 data=BASE/'fresh_inputs'/stamp
 results=BASE/'new_snapshot_results'/stamp
 print('Step 1 of 2: Retrieve Yahoo prices through 2026-12-04.',flush=True)
 subprocess.run([sys.executable,str(BASE/'download_fresh.py'),'--out-dir',str(data)],check=True)
 print('Step 2 of 2: Recalculate historical models and 0%/2%/4% cash-interest cases.',flush=True)
 subprocess.run([sys.executable,str(BASE/'replicate_fresh.py'),'--data-dir',str(data),'--out-dir',str(results)],check=True)
 print('\nCOMPLETED. Review these NEW-DATA results and provenance (not automatically manuscript changes):\n',results/'SUMMARY.md','\n',data/'NEW_DATA_PROVENANCE.json')

if __name__=='__main__':
 try:main()
 except subprocess.CalledProcessError as e:raise SystemExit(f'Run stopped at a failed step (exit {e.returncode}). Do not claim replication completed.')
