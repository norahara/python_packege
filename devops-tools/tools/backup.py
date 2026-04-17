import os
from datetime import datetime


def main():
    
    source = "/etc"
    backup_dir = "/tmp/backups"
    
    os.makedirs(backup_dir, exist_ok=True)
    filename = f"backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.tar.gz"
    
    full_path = os.path.join(backup_dir, filename)
    
    print("Backup boshlanayapti ...")
    os.system(f"tar -czf {full_path} {source}")
    print(f"Backup tayyor {full_path}")