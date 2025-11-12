import psutil, json, time
process_snapshot = {}

def run():
    while True:
        current_processes = {}
        for proc in psutil.process_iter(['pid', 'ppid', 'name']):
            try:
                pid = proc.info['pid']
                current_processes[pid] = proc.info
                if pid not in process_snapshot:
                    log_process(proc.info)
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        process_snapshot.clear()
        process_snapshot.update(current_processes)
        time.sleep(2)

def log_process(info):
    alert = {
        "type": "process_creation",
        "data": info,
        "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
    }
    save_alert(alert)

def save_alert(alert):
    with open("storage/alerts.json", "a") as f:
        f.write(json.dumps(alert) + "\n")
