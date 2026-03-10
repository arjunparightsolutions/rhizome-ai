import os
import shutil
import sys
import subprocess
import logging
import uuid

class SporeEngine:
    """
    Handles the 'Self-Replication' of Mycelium-FS.
    Copies the codebase to a new directory and spawns a child process.
    """
    @staticmethod
    def replicate(current_path: str):
        try:
            # Create a new host directory in TEMP
            temp_root = os.environ.get('TEMP') or os.environ.get('TMP') or '/tmp'
            child_id = str(uuid.uuid4())[:8]
            new_host = os.path.join(temp_root, f"mycelium_spore_{child_id}")
            
            logging.info(f"SporeEngine: Casting spores to {new_host}...")
            
            # Copy the entire project structure
            # We exclude __pycache__ and .git if they exist
            shutil.copytree(current_path, new_host, ignore=shutil.ignore_patterns('__pycache__', '.git', '*.db'))
            
            # Spawn the child process
            # Use 'python' or sys.executable to run main.py in the new location
            # We use a detached process to ensure it lives independently
            subprocess.Popen(
                [sys.executable, "main.py"],
                cwd=new_host,
                creationflags=subprocess.CREATE_NEW_CONSOLE if sys.platform == "win32" else 0,
                start_new_session=True
            )
            
            logging.info(f"SporeEngine: Child process spawned in {new_host}")
            return True
        except Exception as e:
            logging.error(f"SporeEngine: Replication failed: {e}")
            return False
