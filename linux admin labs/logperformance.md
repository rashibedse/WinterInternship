Task 6: Processes, Logs & Performance

Monitor system health and analyze system activity.

Monitor running processes using top or htop.

Identify processes consuming high CPU or memory.

Restart services safely when required.

Analyze system logs using journalctl.

Extract logs for a specific time range for troubleshooting.

We start up top with the top command and i can see that there are 2 users in the systems of mine: kali and root- where kali is me1 task is running out total 192 and we have the process table and the system has been running for 1 hour 3 minutes. 
![alt text](image-16.png)

We are gonna use top throughout
In top- if we press P: well get processes sorted by CPU consumption so
Process ID 739 seems to be the process using the most amount of CPU% which is Xorg (the display server) and the process consuming the highest amount of memory is process id 1327- xfdesktop (the desktop manager)

Also since nginx is disabled: i restarted it and thus the status shows: 
![alt text](image-17.png)

Running the sudo journalctl -f command to see the most recent logs made in the system. So in this image we can see- the various times I have run the aboce command and tested its variations. we use the -f flag for seeing the tail end of journalctl because journalctl spins up the oldest logs- from the time of initialization of the VM. 

![alt text](image-18.png)

After running sudo journalctl --since "2025-12-16 6:00:00" --until "2025-12-16 6:30:00" which is the duration i have run my kali linux vm we get the entire log history of whatever i have done til now: 
![alt text](image-19.png)

