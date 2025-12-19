Task3: EBS + EFS (Advanced Storage)
EBS stands for Elastic Block Storage whhich is EC2 bound- which persists even if the instance reboots. We created the EBS Volume with volume type gp3 and size 20GB. Availability Zone is given us-east-1a which is the same as projectAppServer with encrytion enabled. We attach the volume to the projectAppServer instance and give device: /dev/xvdbf. Also here we assign 2 key-value pairs in tags: which will come handy for Amazon DLM later. We add Name:projectAppServer-EBS-20Gb and Backup:true
![Create Encrypted EBS Volume](image-12.png)

Then we SSH into the App Server from our Bastion EC2 instance and enter lsblk- where we would see nvme1n1 instead of our expected xvdbf. We can recognize it is indeed the disk we added because the size of that disk is exactly 20GB. We thne format the volume wwith 
sudo mkfs.ext4 /dev/nvme1n1
Create mount point and mount the new disk to /app-data
![Mounting the new disk on the App Server](image-13.png)
To make it persistent across rebooting, we enter blkid- block id to get the uuid: stands for universally unique identifier which is baked into the filesystem when we format the ebs volume. It never changes- thus it acts as the perfect label to enter into /etc/fstab- making the mounting process automated evrytime on reboot. Contents of the fstab file is entered as follow: uuid /app-data ext4 defaults,nofail 0 2
![Making the disk persistent across rebooting](image-14.png)
And we have done reboot in the above image so if we now check app-data again: we have the file with its contents intact
![verfied ebs persistence](image-15.png)
For automating EBS Snapshots- we left click on the EBS volume and get the option to create a snapshot lifecycle policy. A new role is assigned here: AWDataLifecycleManagerDefaultRole and with EBS Snapshot Policy and assign tag to be used as the Backup:True key value pair. Schrdule is set to Daily, every 1 hour starting at 14:00 retaining 2 snapshots at a time in the database. We can create snapshots of the system instantaneously: they get saved in the Snapshots database in EBS or we can automate them.
![EBS Snapshot Automation using Amazon DLM](image-16.png)
Next we create EFS which is of network file system type whose core is sharing files across multiple ec2s. They are mainly used for shared contetns and shared uploads. We create the file system connecting it to projectVPC and also- I created a new EC2 instance just for this purpose: named projectAppServerEC2 in Private Subnet B- sharing the security group with original app server so we can ssh to that through Bastion Server too. 
![projectEFS created](image-17.png)
After creation we go to Networking and we create 2 mount targets: one for each availablity zone adn we create a new security group: projectEFSSecurityGroup which has inbound rules set to allow NFS: port 2049 for projectSG-App. 
Then we open our Debian VM and first download the EFS utils, create /shared which is the mount directory. then we copy the link from attach- to mount efss via dns using nfs client onto /shared. We check and find efs mounted
![EFS Mounted](image-18.png)
Next we add our efs to the fstab file to nsure peristence across reboots too. 
![fstab with ebs and efs mounted for persistence across rebooting](image-19.png)
2 verify shared access we upload a file onto shared in projectAppServer and if we check in projectAppServer2- we can find that same file present: shared storage is working. 
![EFS between 2 instances](image-20.png)