![Create Encrypted EBS Volume](image-12.png)

even though we have attached /dev/xvdbf we get ncme0n1 and nvme1n1:  whihc is 20gb so explain that
![Mounting the new disk on the App Server](image-13.png)
![Making the disk persistent across rebooting](image-14.png)

![verfied ebs persistence](image-15.png)
![EBS Snapshot Automation using Amazon DLM](image-16.png)
![projectEFS created](image-17.png)
![EFS Mounted](image-18.png)
![fstab with ebs and efs mounted for persistence across rebooting](image-19.png)
![EFS between 2 instances](image-20.png)