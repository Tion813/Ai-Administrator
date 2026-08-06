import os
import tempfile
import shutil
import psutil

# ----- Disk cleanup -----
def preview_delete_temp():
    temp_dir = tempfile.gettempdir()
    files_to_delete = []

    for root, dirs, files in os.walk(temp_dir):
        for name in files:
            files_to_delete.append(os.path.join(root, name))
        for name in dirs:
            files_to_delete.append(os.path.join(root, name))

    return files_to_delete

def delete_temp_files(files):
    deleted_count = 0
    for path in files:
        try:
            if os.path.isfile(path):
                os.remove(path)
            else:
                shutil.rmtree(path)
            deleted_count += 1
        except Exception:
            pass  # skip files that cannot be deleted
    return deleted_count

# ----- RAM-heavy apps -----
def preview_high_ram_apps(threshold=300):  # threshold in MB
    apps_to_close = []
    for proc in psutil.process_iter(['name', 'memory_info']):
        mem_mb = proc.info['memory_info'].rss / 1024 / 1024
        if mem_mb > threshold:
            apps_to_close.append((proc.info['name'], mem_mb))
    return apps_to_close

def close_apps(apps):
    closed = []
    for proc in psutil.process_iter(['name', 'memory_info']):
        if proc.info['name'] in [a[0] for a in apps]:
            try:
                proc.terminate()
                closed.append(proc.info['name'])
            except Exception:
                pass
    return closed
