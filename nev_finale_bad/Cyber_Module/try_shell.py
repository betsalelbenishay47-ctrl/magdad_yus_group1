import subprocess

command = ['cd /', 'ls', 'sudo mkdir media/DISK_TRY_1', 'sudo mount -o loop shared_storage.bin /media/DISK_TRY_1']

command = ['cd /', 'ls', '-l']

proc2 = subprocess.run(command, shell=True, text=True, capture_output=True, executable="/bin/bash")
	
print(proc2.stdout)
