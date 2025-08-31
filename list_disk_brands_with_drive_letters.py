import subprocess

def get_disk_drive_mapping():
    """Map each drive letter to its disk brand"""
    try:
        # Get drive to disk mapping using a simpler approach
        result = subprocess.run([
            'powershell', '-Command', '''
            Get-WmiObject -Class Win32_LogicalDisk | ForEach-Object {
                $drive = $_.DeviceID
                $partition = Get-WmiObject -Query "ASSOCIATORS OF {Win32_LogicalDisk.DeviceID='$drive'} WHERE AssocClass=Win32_LogicalDiskToPartition"
                if ($partition) {
                    $disk = Get-WmiObject -Query "ASSOCIATORS OF {Win32_DiskPartition.DeviceID='$($partition.DeviceID)'} WHERE AssocClass=Win32_DiskDriveToDiskPartition"
                    if ($disk) {
                        Write-Output "$drive=$($disk.Model)"
                    }
                }
            }
            '''
        ], capture_output=True, text=True, encoding='utf-8')
        
        mapping = {}
        for line in result.stdout.strip().split('\n'):
            if '=' in line:
                drive, model = line.split('=', 1)
                drive = drive.strip()
                model = model.strip()
                if model and model != "":
                    if model not in mapping:
                        mapping[model] = []
                    mapping[model].append(drive)
        
        return mapping
    except:
        return {}

def main():
    print("DISK BRANDS AND THEIR DRIVE LETTERS:")
    print("=" * 40)
    
    mapping = get_disk_drive_mapping()
    
    if mapping:
        for disk_model, drives in mapping.items():
            drives_str = ", ".join(sorted(drives))
            print(f"{disk_model} -> {drives_str}")
    else:
        print("Unable to map drives to disk models")
        print("Try running as administrator (Yönetici olarak çalıştır)")
        print("Right-click on cmd/powershell -> Run as administrator")

if __name__ == "__main__":
    main()
    input("\nPress Enter to exit...")